"""The rules, with no clock, sound or window."""
import math

import helpers                                                 # noqa: F401
import pytest

from engine import TICK
from game import (BRAKE, CLEAR, FIRE, FULL_HULL, GEODE, HIGH, LEFT, LEVELS,
                  LIVE, MOTH, OVER, READY, RIGHT, SAFE_TIME, SHARD, SPARK,
                  SPARK_LIFE, THRUST, TRACK, WIDE, Game, Rules, offset)


def names(game):
    return [event[0] for event in game.take_events()]


def play(level="standard", empty=True, **rules):
    """A game that has begun. empty: only one still geode, far away."""
    g = Game(Rules(level, **rules), seed=1)
    g.begin()
    while g.state != LIVE:
        g.update(TICK)
    if empty:
        g.things.clear()
        g.moths_left = 0
        g.add(GEODE, 20, 20, 0, 0)
    g.safe = 0
    g.take_events()
    return g


def ahead(g, kind, far, vx=0.0, vy=0.0):
    return g.add(kind, g.x, g.y - far, vx, vy)


# ---- flying --------------------------------------------------------------
def test_turning_and_pushing():
    g = play()
    g.press(RIGHT)
    g.update(1)
    g.release(RIGHT)
    assert math.degrees(g.heading) == pytest.approx(170)
    assert names(g).count("click") == 5
    g.heading = math.pi / 2
    g.press(THRUST)
    g.update(0.5)
    assert g.vx > 100 and abs(g.vy) < 1
    g.release(THRUST)
    fast = g.vx
    g.update(0.5)
    drifting = g.vx
    g.press(BRAKE)
    g.update(0.5)
    assert drifting > fast * 0.8 and g.vx < drifting * 0.4


def test_a_very_short_tap_still_counts():
    """A screen reader can turn a held key into a row of short taps."""
    g = play()
    g.press(LEFT)
    g.release(LEFT)
    g.update(1)
    assert math.degrees(math.tau - g.heading) == pytest.approx(15.3)


def test_the_stick_turns_in_part():
    g = play()
    g.steer = 0.5
    g.update(1)
    assert math.degrees(g.heading) == pytest.approx(85)


def test_the_field_wraps_around():
    g = play()
    g.x, g.vx = WIDE - 5, 200
    g.update(0.1)
    assert 0 < g.x < 100
    thing = g.add(GEODE, WIDE - 10, g.y, 0, 0)
    assert offset(g, thing)[0] < 0
    g.y, thing.x, thing.y = 5, g.x, HIGH - 5
    assert offset(g, thing)[1] == -10


@pytest.mark.parametrize("level", LEVELS)
def test_help_with_turning_depends_on_the_level(level):
    g = play(level)
    g.things.clear()
    g.add(GEODE, g.x + 200, g.y, 0, 0)
    g.press(TRACK)
    g.update(0.2)
    turned = math.degrees(g.heading)
    assert turned == pytest.approx(34 * LEVELS[level].help, abs=0.5)
    g.update(4)
    assert math.degrees(g.heading) == pytest.approx(90, abs=1)
    assert g.on_target()


def test_levels_get_harder():
    levels = list(LEVELS.values())
    for one, two in zip(levels, levels[1:]):
        assert one.pace < two.pace and one.width > two.width
        assert one.help > two.help and one.quicken < two.quicken
        assert one.moth_wait > two.moth_wait and one.geodes <= two.geodes
    assert len(Game(Rules("challenging"), 1).things) == 3


# ---- shooting ------------------------------------------------------------
def test_a_geode_breaks_into_shards_and_they_shatter():
    g = play()
    ahead(g, GEODE, 200)
    g.press(FIRE)
    g.release(FIRE)
    g.update(0.5)
    assert g.score == 10
    assert [t.kind for t in g.things].count(SHARD) == 2
    assert "broken" in names(g)
    g.shots = []
    shard = next(t for t in g.things if t.kind == SHARD)
    g.break_up(shard)
    assert [t.kind for t in g.things].count(SHARD) == 1


def test_holding_goes_on_shooting():
    g = play()
    g.press(FIRE)
    g.update(1)
    assert g.tally.shots == 5


@pytest.mark.parametrize("level", LEVELS)
def test_the_ticks_tell_the_truth(level):
    """If they say that a shot will hit a geode or shard, it does."""
    hits = 0
    for seed in range(40):
        g = Game(Rules(level), seed)
        g.state, g.safe, g.moths_left = LIVE, 99, 0
        g.heading = g.rng.uniform(0, math.tau)
        for _ in range(300):
            if g.on_target():
                break
            g.update(TICK)
            g.heading = g.rng.uniform(0, math.tau)
        else:
            continue
        g.press(FIRE)
        g.release(FIRE)
        g.update(TICK)
        g.release(FIRE)
        g.until.clear()
        g.update(0.85)
        assert g.tally.hits == 1, seed
        hits += 1
    assert hits > 15


# ---- crashes, sparks and moths -------------------------------------------
def test_a_crash_and_the_time_after_it():
    g = play()
    ahead(g, SHARD, 10)
    g.update(TICK)
    assert g.hull == FULL_HULL - 1 and "crash" in names(g)
    ahead(g, SHARD, 10)
    g.update(SAFE_TIME - 0.1)
    assert g.hull == FULL_HULL - 1
    g.things = [t for t in g.things if t.kind == GEODE]
    g.hull, g.safe = 1, 0
    ahead(g, SHARD, 10)
    g.update(TICK)
    assert g.state == OVER and not g.won and names(g)[-1] == "over"


def test_a_crash_never_leaves_a_spark_that_mends_it():
    for seed in range(20):
        g = play()
        g.rng.seed(seed)
        ahead(g, SHARD, 10)
        g.update(0.1)
        assert g.hull == FULL_HULL - 1


def test_danger_is_told_in_time_and_only_if_it_is_real():
    g = play()
    thing = ahead(g, GEODE, 300, 0, 150)
    warned = None
    for tick in range(400):
        if warned is None and g.danger() is thing:
            warned = tick
        g.update(TICK)
        if g.hull < FULL_HULL:
            break
    assert warned is not None and 0.8 < (tick - warned) * TICK < 1.4
    g = play()
    ahead(g, GEODE, 300, 0, -150)
    assert g.danger() is None
    ahead(g, SPARK, 100, 0, 150)
    assert g.danger() is None


def test_sparks_mend_the_hull_and_fade():
    g = play()
    g.hull = 2
    ahead(g, SPARK, 10)
    g.update(TICK)
    assert g.hull == 3 and g.score == 5 and "caught" in names(g)
    g.hull = FULL_HULL
    ahead(g, SPARK, 10)
    g.update(TICK)
    assert g.hull == FULL_HULL
    spark = g.drift(SPARK, 500, 20)
    spark.vx = spark.vy = 0
    g.update(SPARK_LIFE + 0.1)
    assert spark not in g.things and "faded" in names(g)


def test_moths_come_to_you():
    g = play()
    moth = ahead(g, MOTH, 300)
    g.update(3)
    assert g.bearing(moth)[0] < 200


def test_moths_arrive_one_at_a_time_and_belong_to_the_sector():
    g = play()
    g.moths_left, g.moth_timer = 2, 1.0
    g.safe = 99
    g.update(1.1)
    assert names(g).count("moth") == 1 and g.moths_left == 1
    g.things.clear()                     # no targets: the last one comes
    g.update(0.02)
    assert g.moths_left == 0 and g.state == LIVE
    g.things.clear()
    g.update(0.02)
    assert g.state == READY and g.sector == 2


# ---- sectors -------------------------------------------------------------
def test_the_next_sector_waits_and_is_harder():
    g = play()
    g.score, g.vx = 0, 100
    pace = g.pace
    g.things.clear()
    g.update(TICK)
    assert g.state == READY and g.sector == 2 and g.score == CLEAR
    assert names(g) == ["sector_done"] and g.pace > pace
    assert len(g.things) == 3 and g.moths_left == 1 and not g.vx
    before = [(t.x, t.y) for t in g.things]
    g.update(3)
    assert before == [(t.x, t.y) for t in g.things]
    assert all(g.bearing(t)[0] > 250 for t in g.things)


def test_eight_sectors_end_and_the_endless_drift_does_not():
    for sectors, state in ((8, OVER), (0, READY)):
        g = play(sectors=sectors)
        g.sector = 8
        g.things.clear()
        g.update(TICK)
        assert g.state == state and g.won == (state == OVER)


# ---- practice ------------------------------------------------------------
def test_practice_never_ends_and_never_scores():
    for drill in ("aim", "sparks", "dodge", "moths"):
        g = Game(Rules(drill=drill), 1)
        g.begin()
        g.update(1.5)
        assert len(g.things) == 1
        for _ in range(8):
            for thing in g.things:
                thing.x, thing.y = g.x, g.y
            g.update(2)
        assert g.state == LIVE and g.hull == FULL_HULL and not g.score
        assert g.tally.count > 4


def test_dodging_can_be_done_and_must_be():
    for push in (False, True):
        good = bad = 0
        for seed in range(12):
            g = Game(Rules(drill="dodge"), seed)
            g.begin()
            while not (g.tally.good or g.tally.crashes):
                g.update(TICK)
                thing = g.danger()
                if thing and push:       # to the side of it
                    dx, dy = offset(g, thing)
                    g.heading = math.atan2(dx, -dy) + math.pi / 2
                    g.press(THRUST)
            good, bad = good + g.tally.good, bad + g.tally.crashes
        assert (good, bad) == ((12, 0) if push else (0, 12))


def test_no_shots_where_you_practice_something_else():
    g = Game(Rules(drill="dodge"), 1)
    g.begin()
    g.update(3)
    g.press(FIRE)
    g.update(1)
    assert not g.tally.shots and not g.on_target()


# ---- the same game every time --------------------------------------------
def test_the_frame_rate_changes_nothing():
    ends = []
    for steps in (1, 3, 7):
        g = Game(Rules(), 5)
        g.begin()
        done = 0
        while done < 2100:
            if done % 210 == 0:
                g.press((THRUST, RIGHT, FIRE)[done // 210 % 3])
            if done % 210 == 105:
                g.held.clear()
            g.update(steps * TICK)
            done += steps
        ends.append((g.score, g.hull, round(g.x, 6), round(g.y, 6),
                     len(g.things)))
    assert ends[0] == ends[1] == ends[2]
