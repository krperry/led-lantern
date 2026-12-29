# Testing

## Automatic tests

    uv run pytest

- `tests/test_game.py`: the rules, with no clock or device
- `tests/test_app.py`: this game's keys, sounds and words, and a player who
  uses only the sounds
- `tests/test_shell.py`: menus, settings, speech, stopping, high scores and
  missing sound devices

They use dummy sound and video devices, and also run on GitHub for every push.
The build script starts the compiled game with `--self-test`, which checks its
files, its sound device and its speech libraries.

## What the tests of this game cover

- Turning, pushing, braking, drifting, and the field that wraps around
- That a very short tap still counts
- That whenever the ticks say that a shot will hit, it does, on every level
- That the crash warning comes in time, and only if it is real
- Geodes, shards, sparks and moths, points, the hull and the end
- That each level is harder than the one before
- That practice never ends and never scores, and that every geode in Dodging
  can be dodged
- That the same presses and the same seed give the same game at different
  frame rates
- That sounds tell the side, the distance, and what is behind you
- That things take turns, and all of the nearest are heard
- That all kinds, sides and distances differ in mono
- That sounds and speech never change a game
- Game controllers, with a pretend one
- A scripted player who hears only the sounds and reacts after 0.3 seconds. It
  clears three sectors on easy and on standard, with F.

That scripted player knows the sounds perfectly. It shows that the information
is there, and not that a person finds it easy.

## Tests that need a person

None of these had been done when version 1.0.0 was released.

- [ ] JAWS: every menu, a whole game, every question key
- [ ] NVDA: the same
- [ ] Windows speech with no screen reader running: the same
- [ ] Learn the sounds from scratch with ACCESSIBILITY.md, never having played
- [ ] A whole game in stereo with headphones
- [ ] A whole game in mono with one ear
- [ ] A whole game by keyboard with the screen off
- [ ] A blind and a sighted player taking turns or comparing scores
- [ ] Whether any sound is unpleasant, too loud or hides another
- [ ] Wireless headphones
- [ ] A real game controller: every button, the shaking, and pulling it out
- [ ] Install, play and uninstall on a clean computer
- [ ] High contrast and full screen, by a player with low vision

## Known limits

- The delay from a key press to the sound was not measured. The mixer's buffer
  is about 6 thousandths of a second, and the sound card adds more.
- The installer is not signed.
- Linux and macOS have not been tried.
