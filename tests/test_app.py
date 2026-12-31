"""Keys, sounds and words, and a player who only listens."""
import math
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

import main
from game import (GEODE, LEVELS, LIVE, MOTH, OVER, READY, SET_TIME, SHARD,
                  SPARK, THRUST, TRACK, Rules)


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start(Rules(), seed=1)
    return app


def press(app, *keys):
    for key in keys:
        app.key(key)
        app.key_up(key)


def go(app, *things, **rules):
    """A field with only these: (kind, right, ahead)."""
    app.start(Rules(**rules), seed=1)
    g = app.game
    press(app, pygame.K_SPACE)
    run_for(app, SET_TIME + 0.02)
    assert g.state == LIVE
    g.things.clear()
    for kind, right, ahead in things:
        g.add(kind, g.x + right, g.y - ahead, 0, 0)
    g.safe = 0
    app.calm()
    app.played.clear()
    return g


# ---- keys ----------------------------------------------------------------
def test_a_game_by_keyboard(app):
    assert app.spoken[-1] == ("Sector 1: Quiet Shoals. 2 geodes. Press Space "
                              "to start.")
    press(app, pygame.K_LEFT)
    assert app.game.state == READY and heard(app, "empty")
    g = go(app, (GEODE, 0, 200), (GEODE, -300, 0))
    press(app, pygame.K_SPACE)
    run_for(app, 0.5)
    assert heard(app, "shot") and heard(app, "broken")[0][2] == GEODE
    app.key(pygame.K_UP)
    run_for(app, 0.1)
    assert g.doing(THRUST) and app.channels["engine"].get_busy()
    app.key_up(pygame.K_UP)
    run_for(app, 0.1)
    assert not app.channels["engine"].get_busy()
    app.key(pygame.K_f)
    assert g.doing(TRACK)


def test_stopping_lets_go_of_everything(app):
    g = go(app, (GEODE, 200, 0))
    for key in (pygame.K_RIGHT, pygame.K_UP, pygame.K_SPACE):
        app.key(key)
    run_for(app, 0.1)
    app.handle(pygame.event.Event(pygame.WINDOWFOCUSLOST))
    before = app.board_view()
    run_for(app, 2)
    assert app.page == "Game menu" and app.board_view() == before
    assert not g.held and not app.channels["engine"].get_busy()


def test_asking_never_changes_the_game(app):
    g = go(app, (GEODE, 0, 200), (SHARD, 100, 0), (SPARK, 0, -320),
           (MOTH, -400, 0))
    g.vx = 100
    words = {
        pygame.K_d: "Shard 3 o'clock close, geode 12 o'clock near, spark 6 "
                    "o'clock far.",
        pygame.K_g: "1 spark: 6 o'clock far.",
        pygame.K_w: "You drift toward 3 o'clock.",
            pygame.K_l: "You drift toward 3 o'clock.",
        pygame.K_e: "Hull 4 of 4.",
        pygame.K_s: "Score 0. Sector 1, Quiet Shoals. 3 targets left.",
        pygame.K_k: "0 of 0 shots hit. 0 sparks caught. 0 crashes."}
    for key, text in words.items():
        before = app.board_view(), g.ticks
        press(app, key)
        assert app.spoken[-1] == text
        assert (app.board_view(), g.ticks) == before
    g.things, g.vx = [], 0
    press(app, pygame.K_d)
    assert app.spoken[-1] == "Nothing is near."
    press(app, pygame.K_l)
    assert app.spoken[-1] == "You stand still."


# ---- sounds --------------------------------------------------------------
def test_sounds_tell_the_side_the_distance_and_what_is_behind(app):
    seen = []
    really = app.play

    def play(group, name, *details, side=0, reach=3, **how):
        if name == "voice":
            seen.append((*details, side))
        really(group, name, *details, side=side, reach=reach, **how)
    app.play = play
    for place, behind, side in (((0, 100), False, 0), ((0, -100), True, 0),
                                ((100, 5), False, 6), ((-100, 5), False, -6),
                                ((70, -70), True, 4)):
        go(app, (GEODE, *place))
        seen.clear()
        run_for(app, 0.4)
        kind, back, near, where = seen[0]
        assert (kind, back, where) == (GEODE, behind, side)
        assert near >= 3
    go(app, (GEODE, 0, 340))
    seen.clear()
    run_for(app, 0.4)
    assert seen[0][2] <= 1


def test_things_take_turns_and_all_are_heard(app):
    go(app, (GEODE, 0, 120), (SHARD, 200, 0), (MOTH, -250, 0),
       (SPARK, 0, -250), (GEODE, 300, 300))
    app.game.chase = lambda moth: None
    times, count = [], 0
    for tick in range(500):
        app.update(0.01)
        times += [(tick, p) for p in app.played[count:] if p[1] == "voice"]
        count = len(app.played)
    for (one, played), (two, _) in zip(times, times[1:]):
        length = app.sound("voice", *played[2:]).get_length()
        assert (two - one) * 0.01 > length
    kinds = [p[2] for _, p in times]
    assert all(kinds.count(kind) >= 4 for kind in
               (GEODE, SHARD, MOTH, SPARK))


def test_the_ticks_and_the_warning(app):
    g = go(app, (GEODE, 200, 0))
    run_for(app, 0.5)
    assert not heard(app, "on_target") and not heard(app, "warning")
    g.heading = math.pi / 2
    run_for(app, 0.5)
    assert len(heard(app, "on_target")) >= 4
    g.things[0].vx = -120
    run_for(app, 0.5)
    assert heard(app, "warning")[0][2] is False
    g.heading = -math.pi / 2
    app.played.clear()
    run_for(app, 0.3)
    assert heard(app, "warning")[0][2] is True


def test_low_hull_can_be_heard(app):
    g = go(app, (GEODE, 200, 0))
    run_for(app, 1.5)
    assert not heard(app, "heart")
    g.hull = 1
    run_for(app, 1.5)
    assert heard(app, "heart")


def test_everything_is_different_in_mono(app):
    app.chosen["Speakers"] = "mono"

    def wave(name, *details, side=0):
        return pygame.sndarray.array(app.sound(
            name, *details, side=side, reach=main.SIDE)).tobytes()
    made = {wave("voice", kind, behind, near, side=side)
            for kind in (GEODE, SHARD, MOTH, SPARK)
            for behind in (False, True) for near in range(5)
            for side in (-6, -4, -2, 0, 2, 4, 6)}
    assert len(made) == 4 * 2 * 5 * 7


# ---- a player who only listens -------------------------------------------
class Listener:
    """Plays by ear alone, and needs 0.3 seconds to react."""

    def __init__(self, app):
        self.app, self.now, self.queue = app, 0.0, []
        self.ready = 0.0
        really = app.play

        def listen(group, name, *details, **how):
            self.queue.append((self.now + 0.3, name))
            really(group, name, *details, **how)
        app.play = listen

    def update(self):
        app = self.app
        app.update(0.01)
        self.now += 0.01
        while self.queue and self.queue[0][0] <= self.now:
            name = self.queue.pop(0)[1]
            if name == "on_target":
                press(app, pygame.K_SPACE)
        if app.game.state == READY:
            self.ready += 0.01
            if self.ready > 1:
                self.ready = 0.0
                press(app, pygame.K_SPACE)
        elif app.game.state == LIVE:
            app.key(pygame.K_f)


def by_ear(tmp_path, level, seed, sectors):
    app = make_app(tmp_path)
    app.welcoming = False
    app.draw = lambda: pytest.fail("no looking")
    app.start(Rules(level, sectors), seed=seed)
    player = Listener(app)
    while app.game.state != OVER:
        player.update()
    return app


@pytest.mark.parametrize("level", ["easy", "standard"])
def test_sectors_can_be_cleared_by_ear_alone(tmp_path, level):
    games = [by_ear(tmp_path, level, seed, 3).game for seed in range(3)]
    assert sum(game.won for game in games) >= 2


def test_nothing_is_said_during_a_sector(app):
    press(app, pygame.K_SPACE)
    run_for(app, 0.1)
    count, player = len(app.spoken), Listener(app)
    while app.game.state == LIVE or app.game.state == "set":
        player.update()
        assert len(app.spoken) == count


def test_sounds_and_speech_never_change_the_game(tmp_path):
    logs = []
    for choices in ({}, {"Speakers": "mono"},
                    {"Sounds for blind players": "off"}):
        app = make_app(tmp_path)
        app.chosen.update(choices)
        app.welcoming, log, dice = False, [], random.Random(5)
        app.start(Rules(), seed=9)
        for _ in range(300):
            key = dice.choice((pygame.K_RIGHT, pygame.K_LEFT, pygame.K_UP,
                               pygame.K_SPACE, pygame.K_f, pygame.K_d))
            app.key(key)
            run_for(app, 0.05)
            app.key_up(key)
            log.append(app.board_view())
        logs.append(log)
    assert logs[0] == logs[1] == logs[2]


def test_the_sounds_for_blind_players_can_be_turned_off(app):
    app.open_game_menu()
    app.open_page("Settings")            # also in the middle of a game
    assert app.page_items()[app.choice] == "Sounds for blind players: on"
    app.key(pygame.K_RETURN)
    assert app.spoken[-1] == "Sounds for blind players: off"
    go(app, (GEODE, 0, 200), (MOTH, -200, 0))
    count, busy = len(app.spoken), set()
    for key in (pygame.K_UP, pygame.K_f, pygame.K_SPACE):
        app.key(key)
    for _ in range(300):
        app.update(0.01)
        busy |= {name for name, channel in app.channels.items()
                 if channel.get_busy()}
    assert busy == {"result"} or busy == {"result", "arcade"}
    assert len(app.spoken) == count


# ---- speech and the end --------------------------------------------------
def test_a_clear_sector_and_the_end_are_told(app):
    app.actions()["Endless drift"]()
    app.game.begin()
    run_for(app, 1)
    app.game.things.clear()
    run_for(app, 1.2)
    assert app.spoken[-1] == (
        "Sector clear, 50 points. Score 50. Sector 2: Glass Orchard. 3 "
        "geodes and 1 moth. Press Space to start.")
    g = app.game
    press(app, pygame.K_SPACE)
    run_for(app, 1)
    g.hull, g.safe = 1, 0
    g.add(SHARD, g.x, g.y, 0, 0)
    run_for(app, 2)
    assert app.spoken[-1] == (
        "Your hull is broken, in sector 2. Your score is 50. A new high "
        "score! Press Enter for the menu.")
    assert app.records == {"endless standard": 50}
    app.draw()
    press(app, pygame.K_RETURN)
    assert app.page == "Main menu"


def test_each_difficulty_has_its_own_high_score(app):
    for level in LEVELS:
        app.set_option("Difficulty", level)
        for line, name in (("Endless drift", "endless"),
                           ("Eight sectors", "eight")):
            app.actions()[line]()
            assert app.game.rules.level == level
            assert app.record == f"{name} {level}" in app.RECORDS


def test_two_players_get_the_same_field(app):
    app.actions()[main.TWO]()
    g = app.game
    places = [(t.x, t.y) for t in g.things]
    g.state, g.score = OVER, 30
    app.on_over(False)
    run_for(app, 2)
    assert "Player 2, press Enter" in app.spoken[-1]
    press(app, pygame.K_RETURN)
    assert [(t.x, t.y) for t in app.game.things] == places
    app.game.state, app.game.score = OVER, 40
    app.on_over(False)
    run_for(app, 2)
    assert "Player 2 wins, 40 to 30." in app.spoken[-1]


def test_every_kind_of_game_starts_and_draws(app):
    for line in [*main.App.GAMES[main.EXTENDED],
                 *main.App.PAGES[main.DRILLS]]:
        if line in app.actions():
            app.leave_game()
            app.actions()[line]()
            assert app.page == "game", line
            press(app, pygame.K_SPACE)
            for _ in range(6):
                run_for(app, 0.5)
                app.draw()
                press(app, pygame.K_s)
                assert app.what_to_do()


def test_each_kind_can_be_seen(app):
    for contrast in ("off", "on"):
        app.chosen["High contrast"] = contrast
        for kind in (GEODE, SHARD, MOTH, SPARK):
            g = go(app, (kind, 150, 0))
            app.drawn = None
            app.draw()
            x, y = next(app.panel.places(g.things[0], 0))
            assert sum(app.screen.get_at((x, y))[:3]) > 200, kind


# ---- game controllers ----------------------------------------------------
class FakePad:
    id, stick, buttons = 1, 0.0, ()

    def read(self):
        return self.stick, 0.0, set(self.buttons)


def test_a_controller_plays_and_chooses(app):
    pad = FakePad()
    app.pads.all = {1: pad}
    app.chosen["Game controllers"] = "on"
    g = go(app, (GEODE, 300, 0))
    pad.stick, pad.buttons = 1.0, ("rt", "a")
    run_for(app, 0.1)
    assert g.steer == 1 and g.doing(THRUST) and g.tally.shots == 1
    pad.stick, pad.buttons = 0.0, ("start",)
    run_for(app, 0.02)
    assert app.page == "Game menu" and not g.held and not g.steer
    pad.buttons = ()
    run_for(app, 0.02)
    pad.buttons = ("down",)
    run_for(app, 0.02)
    assert app.spoken[-1] == main.AGAIN
    app.chosen["Game controllers"] = "off"
    pad.buttons = ()
    run_for(app, 0.02)
    pad.buttons = ("down",)
    run_for(app, 0.02)
    assert app.spoken[-1] == main.AGAIN


def test_losing_the_controller_stops_the_game(app, monkeypatch):
    if not app.pads.ready:
        pytest.skip("no controllers here")
    go(app, (GEODE, 300, 0))
    app.pads.all = {1: FakePad()}
    app.chosen["Game controllers"] = "on"
    app.handle(pygame.event.Event(pygame.JOYDEVICEREMOVED, instance_id=1))
    assert app.page == "Game menu" and "disconnected" in app.spoken[-1]
