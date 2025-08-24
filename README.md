# Bubble Game

Bubble Game is a fun and interactive hand-gesture-controlled bubble-popping game built using OpenCV, Mediapipe, and Pygame. The game uses your webcam to track your hand movements, allowing you to pop bubbles on the screen with your finger.

## Features

- **Hand Gesture Control**: Use your index finger to pop bubbles.
- **Dynamic Gameplay**: Bubbles spawn at random locations and grow over time.
- **Game Over Condition**: The game ends when the screen is filled with bubbles.
- **Sound Effects**: Enjoy popping sounds and a game-over sound for an immersive experience.
- **Restart and Mute Options**: Restart the game or toggle sound effects with simple key presses.

---

## How to Play

1. **Objective**: Pop as many bubbles as you can before the screen fills up.
2. **Controls**:
   - Use your index finger to pop bubbles.
   - Press `M` to toggle sound on/off.
   - Press `R` to restart the game after a game over.
   - Press `ESC` to exit the game.
3. **Game Over**: The game ends when the bubbles occupy 80% of the screen.

---

## Setup Instructions

### Prerequisites

Ensure you have the following installed on your system:
- Python 3.12 or higher (as specified in `.python-version`)
- A webcam for hand tracking

### Installation

1. Clone the repository or download the project files.
2. Navigate to the project directory:
   ```bash
   cd bubble_game
   ```
3. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv .venv
   ```
4. Activate the virtual environment:
   - On Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```
5. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   Alternatively, you can manually install the dependencies listed in `pyproject.toml`:
   ```bash
   pip install opencv-python mediapipe numpy pygame
   ```

6. Place the sound files (`pop.wav` and `game-over.wav`) in the same directory as the game files.

---

## Running the Game

To start the game, run the following command:
```bash
python bubble_game.py
```

---

## Project Structure

```
bubble_game/
├── bubble_game.py      # Main game logic
├── main.py             # Entry point (currently a placeholder)
├── pop.wav             # Sound effect for popping bubbles
├── game-over.wav       # Sound effect for game over
├── pyproject.toml      # Project metadata and dependencies
├── README.md           # Project documentation
├── .gitignore          # Git ignore rules
├── .python-version     # Python version specification
```

---

## Key Libraries Used

- **OpenCV**: For capturing webcam input and rendering the game visuals.
- **Mediapipe**: For hand tracking and gesture recognition.
- **Pygame**: For sound effects and audio management.
- **NumPy**: For mathematical operations.

---

## Future Enhancements

- Add difficulty levels (e.g., faster bubble spawning as the score increases).
- Introduce power-ups or special bubbles.
- Add a leaderboard to track high scores.
- Improve the UI with better graphics and animations.

---

## Author

**Raghu Rammohan**  
Email: [rraghu214@outlook.com](mailto:rraghu214@outlook.com)

---

## License

This project is licensed under the MIT License. Feel free to use, modify, and distribute it as you like.

---

Enjoy the game and happy popping! 🎈