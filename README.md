# LED Lantern

A game of drifting and shooting among lights, in the style of old LED
handhelds. You fly the Lantern, a small salvage tug lost in a dark field.
Crack the humming geodes, shatter the shards that fly out, and catch the
sparks they leave to mend your hull. Watch for moths, because they come to
your light. You can play it entirely by ear, from the pilot's seat. Sighted
players see the whole field in lights. Both play the same game by the same
rules.

It is made from Ken Perry's game Lantern Drift.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-lantern/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it.

To run from the source code instead, install [uv](https://docs.astral.sh/uv/)
and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none. Stereo headphones are best, but one ear or
one speaker is enough.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the whole game by ear.

## How to play

1. Press the Space bar to start a sector.
2. Turn with Left and Right Arrow toward the nearest sound, until it is bright
   and in the middle. Or hold F, which turns you by itself.
3. When you hear fast high ticks, a shot will hit. Press the Space bar.
4. When you hear a buzzing double beep, something is about to hit you. Shoot
   it, or push away with Up Arrow.
5. Fly into sparks, which ring like small bells. They mend your hull.
6. Shoot everything else, and the sector is clear.

Players who can see the field can turn off the sounds for blind players in
Settings. Then only the game sounds are left: the bells, and what breaks,
crashes or is caught. Game sounds, also in Settings, turns those off too.

## Keys

| Key | What it does |
|---|---|
| Left and Right Arrow | Turn. A short tap turns a little. |
| Up Arrow | Push the way you face. You keep drifting afterward. |
| Down Arrow | Brake |
| Space bar | Start a sector. Shoot. Hold it to go on shooting. |
| F | Hold it to turn toward the nearest target |
| D | The three nearest things, and where they are |
| G | Sparks, and where they are |
| W | How you drift |
| E | Hull |
| S | Score, sector and how many targets are left |
| K | Numbers of this game |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

Places are told like a clock around you: 12 o'clock is ahead, 3 is to your
right, and 6 is behind you. Close is less than 150 steps away, near is less
than 300, and far is more. The question keys never change the game.

## Rules

### The field

The field is 1000 steps wide and 700 high. It wraps around: if you fly out at
one edge, you come back at the other. So do all other things.

| Thing | What it does | Points |
|---|---|---|
| Geode | Drifts slowly. Breaks into two shards. | 10 |
| Shard | Small and quicker. Three in ten leave a spark. | 25 |
| Moth | Comes after you, but cannot turn sharply | 60 |
| Spark | Fly into it. It mends one part of the hull, and fades after 20 seconds. | 5 |

### Your ship

- You turn by 170 degrees in a second.
- A shot flies for 0.8 seconds. Then it is gone. You can shoot every 0.22
  seconds.
- The hull has 4 parts. A crash takes one, and breaks what you hit, but
  leaves no spark. Then nothing can hit you for 3 seconds.
- Without a hull, the game is over.

### Sectors

- The first sector has 2 geodes, and each sector has one more, up to 7.
  Challenging starts with 3.
- Moths come from the second sector on: one there, two in the third, and up to
  5. They come one at a time.
- A sector is clear when no geode, shard or moth is left. That gives 50
  points, times the number of the sector.
- Then you come to rest, and the next sector waits until you start it. Your
  hull stays as it is.
- The first eight sectors are Quiet Shoals, Glass Orchard, The Low Choir,
  Tinder Reach, Moth Harbor, The Long Hush, Brindle Deep and Last Lamp. In the
  endless drift the names then begin again.

### Difficulty

| | Easy | Standard | Challenging |
|---|---|---|---|
| Speed of everything else | 0.6 | 1 | 1.4 |
| It grows in each sector by | 2 percent | 5 percent | 8 percent |
| How far a shot may miss and still hit | 14 steps | 8 steps | 3 steps |
| How fast F turns you | As fast as the arrows | 0.6 of that | 0.3 of that |
| Seconds between moths | 14 | 10 | 6 |
| Geodes in the first sector | 2 | 2 | 3 |

## Choose a game

The main menu has these lines, in this order:

1. **Play** starts the chosen game at once.
2. **Game** chooses which one that is.
3. **Options** has the difficulty and the practice.
4. **High scores**, **Settings** and **Help** come last.

The game remembers what you chose, also the next time you start it.

The games are:

- **Endless drift:** sector after sector, until your hull breaks.
- **Eight sectors:** it ends when Last Lamp is clear.
- **Two players, one after the other:** both start in the same field. The
  higher score wins.

## Options

- **Difficulty:** easy; standard; challenging. At first standard. All games
  and the practice use it, and each difficulty has its own high scores.
- **Practice:** Aiming; Catching sparks; Dodging; Moths; Practice guide. In
  practice your hull cannot break, and it goes on until you leave it.

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### In the game

| Control | What it does |
| --- | --- |
| Left stick, or left and right on the directional pad | Turn. The stick can turn slowly too. |
| Right trigger, or up | Push. |
| Left trigger, or down | Brake. |
| A, or right bumper | Start a sector, shoot. Hold it to go on shooting. |
| X, or left bumper | Hold it to turn toward the nearest target. |
| Y | The three nearest things, and where they are. |
| Back | Score, sector and how many targets are left. |
| Start | Stop the game and open the game menu. |
| Press the left stick | The last message again. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Sparks, and where they are; How you drift; Hull; Numbers of this game. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Lantern`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech.
- Game sounds: on or off. These are all the other sounds in a game. When off,
  the sounds for blind players and the opening announcement do not change.
- Announcements: full, short or off
- Speakers: stereo or mono. Mono replaces left and right with ticks that you
  can count.
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works, but is never needed. Leaving the window stops
the game. When you go on, three ticks count you in.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them:

    uv run make_announcement.py

That uses Windows speech. To use a better voice, record the words and the last
line as two 16-bit WAV files:

    uv run make_announcement.py --voice words.wav --call shout.wav

The other sounds in it are made by `sounds.py`. There is no music. If the file
is missing, the game's own speech welcomes you.

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDLanternSetup-<version>.exe` with Inno Setup 6. The
installer needs no administrator password, and players do not need Python. If
Inno Setup is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

This runs the tests, builds the installer, and publishes it on GitHub with the
changelog's part as the notes. You need the [GitHub command
line](https://cli.github.com/).

## Files

- `game.py`: the rules, with no sound, picture or keys
- `engine.py`: the steady clock under the rules
- `gamemenu.py`: the main menu, with the games and their options
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: this game's keys, words and use of sounds
- `pad.py`: game controllers
- `shell.py`: menus, speech, settings and the window
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `picture.py` and `panel.py`: the drawing
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Lantern is open source under the [MIT License](LICENSE). It is by Ken
Perry. It is made from his game Lantern Drift, and builds on [LED
Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a new game in the style of old LED handhelds. It is not connected with
Mattel or any other maker, and contains no part of their programs, manuals or
artwork.
