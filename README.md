🔥 Fire Detection & Alarm System using YOLOv8
📌 Project Overview

This project is a real-time Fire Detection and Alarm System built using YOLOv8, OpenCV, and Tkinter GUI. The system detects fire through a webcam feed and triggers an alarm when fire is detected.

The model is trained using a custom fire dataset and can detect small fire sources such as matchsticks, lighters, and larger flames.

🎯 Features

✅ Real-time fire detection using webcam
✅ Alarm system triggered when fire is detected
✅ Tkinter GUI for user interaction
✅ Custom trained YOLOv8 model
✅ Adjustable detection sensitivity
✅ Easy deployment and execution

🧠 Technologies Used

Python

YOLOv8 (Ultralytics)

OpenCV

Tkinter

Pygame

Pillow (PIL)

📂 Project Structure

Fire_Detection_Project/
│
├── best.pt                # Trained YOLO model
├── fire_alarm.py          # Webcam fire detection script
├── tkinter_fire_app.py    # GUI based fire detection system
├── sound_test.py          # Alarm sound testing
├── fire_alarm.mp3         # Alarm sound file
├── requirements.txt       # Required libraries
└── README.md              # Project documentation


⚙️ Installation
Step 1: Clone Repository

git clone <https://github.com/RadheyaGaikwad/Fire-Detection-Project.git>
cd Fire_Detection_Project


Step 2: Create Virtual Environment
python -m venv venv

Step 3: Activate Virtual Environment
venv\Scripts\activate

Linux / Mac
source venv/bin/activate

Step 4: Install Dependencies
pip install -r requirements.txt


🔥 Run Simple Webcam Detection
python fire_alarm.py

🔧 Detection Threshold Configuration

The model is configured with a lower confidence threshold to detect small fire sources such as matchsticks or lighter flames.

Current threshold is intentionally kept lower for sensitive detection.

Example:

if label == "fire" and conf > 0.35:

Threshold Guidelines
Threshold	Behavior
0.30 – 0.40	Detects small flames (matchsticks, lighters)
0.50 – 0.70	Balanced detection
0.70+	Only strong and clear fire detection
🧪 Note

Lower threshold improves sensitivity but may increase false alarms.
Higher threshold reduces false alarms but may miss small fire sources.

📸 How It Works

Webcam captures live video feed

YOLOv8 detects fire in each frame

If fire detected → Alarm sound plays

GUI displays detection results

📊 Model Training

The YOLOv8 model was trained on a custom fire dataset using GPU acceleration.

Training includes:

Fire images

Smoke images

Data augmentation

Custom dataset splitting (train / validation / test)



🔮 Future Improvements

Mobile App Integration

Cloud-based fire monitoring

SMS / Email alert system

Multi-camera support

Industrial safety integration





👨‍💻 Author

Radheya Gaikwad
AI & Data Science Engineering Student
Python | Machine Learning | Computer Vision