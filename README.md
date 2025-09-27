"# Python 2048 Game

A console-based implementation of the popular 2048 puzzle game written in Python. Slide numbered tiles on a 4x4 grid to combine them and create a tile with the number 2048!

## Features

- **Classic 2048 gameplay**: Combine tiles with the same number to reach 2048
- **Console interface**: Clean, text-based display that works in any terminal
- **Keyboard controls**: Use WASD keys for movement
- **Real-time gameplay**: Smooth 30 FPS gameplay experience
- **Game over detection**: Automatically detects when no more moves are possible

## How to Play

1. Use the keyboard to move tiles in four directions:

   - **W** - Move up
   - **A** - Move left
   - **S** - Move down
   - **D** - Move right
   - **Q** - Quit game

2. When two tiles with the same number touch, they merge into one with double the value
3. After each move, a new tile (2 or 4) appears in a random empty spot
4. The goal is to create a tile with the number 2048
5. Game ends when the board is full and no more moves are possible

## Installation

1. Make sure you have Python 3.x installed on your system
2. Clone this repository:
   ```bash
   git clone https://github.com/catlinh04/python-2048-game.git
   cd python-2048-game
   ```

## Usage

Run the game from the project root directory:

```bash
python -m game.main
```

Or directly:

```bash
python game/main.py
```

## Project Structure

```
python-2048-game/
├── README.md
├── game/
│   ├── __init__.py
│   ├── main.py          # Main game loop and input handling
│   ├── board.py         # Game board logic and state management
│   ├── config.py        # Game configuration and constants
│   ├── move.py          # Movement and merging logic
│   └── renderer.py      # Display and rendering functions
└── utils/
    └── helpers.py       # Utility functions
```

## Game Configuration

The game can be customized by modifying `game/config.py`:

- `BOARD_SIZE`: Size of the game grid (default: 4x4)
- `TARGET`: Target number to win (default: 2048)
- `RATE`: Probability of spawning 2 vs 4 tiles (80% chance for 2, 20% chance for 4)

## Requirements

- Python 3.x
- Works on Windows, macOS, and Linux
- No external dependencies required

## Screenshots

The game displays a clean grid layout in your terminal:

```
|   2|     |    4|    |
|    |     |     |  2 |
|    |    4|    8|    |
|   2|     |     |    |
```

## Contributing

Feel free to fork this project and submit pull requests for improvements or bug fixes.

## License

This project is open source and available under the MIT License.

## Credits

Inspired by the original 2048 game created by Gabriele Cirulli."
