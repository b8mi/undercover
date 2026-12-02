# Undercover

A pass-the-phone hidden-word party game for 3–20 players. Everyone receives the same secret word except the impostor(s), who must blend in during the clue round.

## Features

- Add 3–20 player names
- Choose 1–3 impostors
- Seven word categories, including a mixed category
- Add your own comma-separated words
- Private, one-at-a-time role reveal with a pass-the-phone screen
- Discussion, voting, and reveal screens
- Randomized secret word and player reveal order

## Requirements

- Python 3.9 or newer
- Tkinter (included with most standard Python installations)

No third-party Python packages are required.

## Run

```bash
python main.py
```

On some Linux distributions, Tkinter may need to be installed separately through the system package manager.

## How to play

1. Add everyone who is playing.
2. Choose the number of impostors and a word category.
3. Optionally add custom words separated by commas.
4. Start the game and pass the device to each named player when prompted.
5. Each player privately reveals their role, memorizes it, and hides it before passing the device.
6. Once everyone has seen their role, discuss and give clues.
7. Vote for the suspected impostor(s), then reveal the answer.

Regular players see the secret word. Impostors see only **IMPOSTOR**.
