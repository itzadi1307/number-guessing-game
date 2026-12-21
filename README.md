# Number Guessing Game

A fun desktop **Number Guessing Game** built with Python and **Tkinter**, featuring sound effects and animated win/lose visuals.

## Features

- Random secret number between **1 and 100**
- **7 attempts** to guess the correct number
- Instant feedback for each guess (`Too Low`, `Too High`, and input validation)
- **Sound effects** (`click.wav`, `win.wav`, `lose.wav`) using Windows `winsound`
- **Win animation:** colorful fireworks particle burst on the canvas
- **Lose animation:** glass shatter effect with falling shards and window shake
- **Play Again** dialog after each round

## Project Structure

```text
.
├── game.py      # Main Tkinter game application
├── click.wav    # Sound played on a valid guess
├── win.wav      # Sound played when you win
├── lose.wav     # Sound played when you lose
└── README.md    # Project documentation
```

## Requirements

- **Python 3.x** (with Tkinter included)
- **Windows** (recommended for sound playback via the built-in `winsound` module; on other OSes, `winsound` is unavailable so import may fail unless guarded)

## How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/itzadi1307/number-guessing-game.git
   cd number-guessing-game
   ```
2. Run the game:
   ```bash
   python game.py
   ```

## How to Play

1. Enter a whole number between **1** and **100** in the input box.
2. Click **Guess** to submit your guess.
3. Follow the hint (**Too Low** or **Too High**) and keep guessing before your **7 attempts** run out.
4. Choose **Yes** in the prompt to start a new round, or **No** to exit.
