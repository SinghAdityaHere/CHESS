# CHESS

An interactive 2D graphical chess game built from scratch using Python. This project bridges pure logic and graphical interface design, taking the game from a text-based terminal prototype to a complete desktop application with a dynamic visual layout and real-time audio feedback.

## 🚀 Features
* **Full Chess Rule Validation:** Powered by the `python-chess` library, tracking all legal moves, special actions (like pawn promotion), and check/checkmate game states.
* **Interactive 2D GUI:** Built using `pygame-ce` to handle window rendering, smooth mouse click piece selection, and real-time screen updates.
* **Visual Highlights:** Smooth, layered rendering that outlines selected pieces with a dynamic green border overlay.
* **Move History Sidebar:** A custom right-side panel that dynamically translates and logs game history using Standard Chess Notation (SAN) pairs (e.g., `1. e4 e5`).
* **Audio Feedback:** Real-time sound effects triggered instantly upon making a valid move.

## 🛠️ Tech Stack & Tools
* **Language:** Python
* **Graphics & Input:** Pygame Community Edition (`pygame-ce`)
* **Game Logic:** `python-chess`
* **Version Control:** Git & Git Bash

## 🔧 Installation & Setup

1. Install the required dependencies::
   ```bash
   pip install python-chess pygame-ce

2. Clone this repository:
   ```bash
   git clone https://github.com/SinghAdityaHere/CHESS.git

3. Run the game:
   ```bash
   python main.py
