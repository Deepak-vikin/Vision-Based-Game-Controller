# VisionMotion: Vision-Based-Game-Controller

VisionMotion is a real-time computer vision project that enables users to control PC games using natural hand movements through a webcam.

The system captures live video using OpenCV, detects and tracks hand landmarks with MediaPipe, analyzes motion direction, and translates hand movements into keyboard inputs for game interaction.

## Tech Stack
- Python
- OpenCV
- MediaPipe
- NumPy
- Pynput

## Features
- Real-time webcam processing
- Hand landmark detection
- Motion-based direction tracking
- Keyboard input simulation
- Modular software architecture
- Future-ready structure for AI gesture recognition

## Project Structure
- `/main.py` – entry point
- `/visionmotion/camera.py` – webcam input handling
- `/visionmotion/vision.py` – MediaPipe hand landmark detection
- `/visionmotion/motion.py` – movement direction tracking logic
- `/visionmotion/input_controller.py` – keyboard input simulation
- `/visionmotion/app.py` – runtime orchestration

## Setup
```bash
pip install -r requirements.txt
```

## Run
```bash
python main.py
```

Press `q` to quit.
