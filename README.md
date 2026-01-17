# Hand Gesture Controlled Snake Game 🐍✋

This project is a hand-gesture controlled version of the classic Snake game, built using computer vision.
Instead of keyboard controls, the snake is controlled using real-time hand movements captured through a webcam.

The project demonstrates how MediaPipe hand tracking can be combined with OpenCV game rendering to create an interactive and engaging application.

## Technologies
OpenCV – Webcam access, drawing game elements
MediaPipe – Real-time hand detection and landmark tracking
Pygame – Sound effects (eat and game over)
Python – Core programming language

## Features
- Hand gesture based control
- Smooth snake movement
- Score display
- Sound effects(Eating food sound,Game over sound)

## Project Structure
hand_gesture_snake/
│
├── main.py              # Main file: webcam + gesture control
├── snake_game.py        # Snake game logic, score, sounds
├── eat.wav              # Food eating sound
├── game_over.wav        # Game over sound
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation

## Run
pip install -r requirements.txt
python main.py

## Controls
☝ Index finger → Move snake
Q → Quit
