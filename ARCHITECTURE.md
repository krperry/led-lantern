# Architecture

The design follows LED Baseball: a few flat files, with the rules apart from
everything else.

| File | Job | Knows about |
|---|---|---|
| `engine.py` | equal steps of time, and the list of events | nothing else |
| `game.py` | rules, times, chances | `engine.py` |
| `waves.py` | tools for making sounds | nothing else |
| `sounds.py` | this game's sounds | `waves.py` |
| `panel.py` | lights, digits, menus and captions | nothing else |
| `picture.py` | this game's field | `game.py`, `panel.py` |
| `pad.py` | game controllers, as presses of keys | nothing else |
| `gamemenu.py` | the main menu: games and options by type | nothing else |
| `shell.py` | menus, speech, settings, sound channels, main loop | `sounds.py`, `panel.py` |
| `together.py` | what the game shares with the pack: settings, reports, updates |
| `crashlog.py`, `speech.py`, `dialog.py`, `updates.py` | the log, safe speech, questions with buttons, new versions |
| `main.py` | this game's keys, words, menus and use of sounds | all of them |

`engine.py`, `gamemenu.py`, `waves.py`, `panel.py` and `shell.py` are the
same, apart from small fixes, in the other LED games. Each game has its own
copy, so each stands alone.

## The game's state

    ready -> set -> live -> ready -> set -> live ...
                      |
                      +-> over

- `ready` waits for the player. The next sector is already laid out, but
  nothing moves.
- `set` is the short wait between the get-ready notes and the bell.
- In practice, `live` never ends.

## One step of time

1. You turn, push, brake and drift.
2. You shoot.
3. Moths turn toward you, and everything drifts. Old sparks fade.
4. Shots move, and break what they reach.
5. Whatever touches you is a crash, or a spark that you catch.
6. A moth may arrive. If nothing is left, the sector is clear.

## Difficulty

`Level` holds all that differs. `pace` is the speed of everything but you and
your shots, and `quicken` makes it grow with each sector. `width` is how far a
shot may miss. `help` is how fast F turns, as a part of your full speed.

In Lantern Drift only the pace and the width differed. A scripted player that
held F and shot at each tick then never lost on any level. With these numbers
it never crashes on easy in 20 sectors, crashes now and then on standard, and
loses its hull in about the fourth or fifth sector on challenging.

## Keys that are held

Some screen readers turn a held key into a row of short taps. So `press()`
makes each press count for at least 0.09 seconds.

## What is told by sound

`on_target()` and `danger()` in `game.py` work out whether a shot would hit,
and whether something is about to hit you, from how both move. Tests check
that what they say comes true. `listen_around()` in `main.py` gives the four
nearest things their turns. The one that has waited longest, compared with how
often it wants to sound, comes first.

## Controllers

`pad.py` turns buttons into the keys that do the same, so the rest of the game
knows only keys. The stick alone goes to `Game.steer`, because it can turn
slowly. Where pygame has no controllers, such as in the Android app, nothing
in it does anything.

## Time

`update(seconds)` cuts time into steps of a hundredth of a second and calls
`tick()` for each. The rules never look at a clock, a key or a sound device.
So the same presses at the same steps with the same seed always give the same
game. A test plays one game at several frame rates and compares them.

The main loop uses `time.perf_counter`, runs several hundred times a second,
and never catches up by more than a tenth of a second. The picture is drawn at
most 60 times a second, and only when something has changed.

## Events

The rules add to `events` when something happens. `main.py` reads them after
each step. Events make sounds and words, and never change the rules. A test
plays the same game with sounds on, in mono and off, and checks that nothing
differs.

## Sound

Each kind of sound has its own channel. A new sound takes the place of the old
one in its channel, and nothing is ever queued, so no sound comes late. The
mixer's buffer is 256 samples, about 6 thousandths of a second. The delay of a
real sound card has not been measured.

`play(..., side=)` places a sound. In stereo that is a place between the ears.
In mono, `with_ticks()` adds ticks that can be counted.

If the sound device does not open, the game says so, goes on in silence and
offers to try again.

## Speech

`make_speaker()` is LED Football's, using accessible_output2. `announce()`
waits until a result's sounds are over. Questions are answered at once, and
`duck` makes the game softer while they are.

## Stopping

Losing the window, Escape and F1 open the game menu. No time passes there, and
held keys are let go. Going on counts in for just over a second.

## Settings and high scores

`PAGES` lists the menu pages and `OPTIONS` lists every choice with its values
and default. Settings and high scores are two JSON files. They are written to
a new file which then replaces the old one. Values that make no sense are
ignored when they are read.

## The picture and the help page

The picture is made of lights, seven-segment digits and simple shapes. Each
kind of thing has its own shape as well as its own colour. `assets/help.html`
is made from README.md and ACCESSIBILITY.md by `make_help.py`.
