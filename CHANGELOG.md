# Changelog

The version is in `main.py` and `pyproject.toml`, and a test checks that they
match.

## 1.2.0, 31 December 2026

- Grave, the key above Tab, says the last message again. Backspace still does
  it too.
- Some keys moved, so that your left hand reaches them while your right hand
  is on the arrow keys.
- W tells how you drift, in place of L.
- The old keys still work.

## 1.1.0, 31 December 2026

- **Game controllers are now off until you turn them on.** If you play with a
  controller, turn on Game controllers in Settings. You need the keyboard for
  that once. While it is off, the game does not look for controllers at all.
- The game can look for a new version and install it. Choose Check for updates
  in the main menu. It looks by itself only if you turn that on in Settings.
- If the game stops with an error or does not answer any more, it writes a
  report. You can read it, save it, email it or delete it. Your name, your
  files and other personal information are not in it, and nothing is sent
  until you send it yourself.
- Inside LED Games, the game follows the Settings of LED Games, until you
  change a line in the game itself.
- A problem with a screen reader or a controller no longer ends the game. A
  controller that nobody used can be taken away without stopping the game, and
  one that vibrates too slowly is left alone.
- The game also starts when Windows lists no screen.
- The line Game controller in Settings is now called Game controllers, as in
  the other games.

## 1.0.0, 30 December 2026

The first version, made from the game Lantern Drift. The automatic tests pass,
but blind players have not tested it yet, and their reports are very welcome.

- Geodes, shards, sparks and moths in a field that wraps around
- An endless drift, a flight through eight sectors, and a game for two who
  take turns
- Three levels, each with its own high scores
- Practice for aiming, catching sparks, dodging and moths
- Everything can be heard from the pilot's seat: side, distance, and what is
  behind you
- Speech through JAWS, NVDA, other screen readers or Windows
- Stereo, or mono with ticks to count
- Sound lessons and a sound quiz
- Game controllers work too
- An opening announcement and the script that makes it
- A Windows installer
- Open source under the MIT License
- Works with a game controller, in the menus and in the games. The part Game
  controller in the help tells what each button does, and so does Controller
  buttons in the Help menu.
- The controller vibrates with what happens in a game. Controller vibration,
  in Settings, turns that off.
