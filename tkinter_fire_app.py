import cv2
from ultralytics import YOLO
import pygame
import threading
import tkinter as tk
from PIL import Image, ImageTk

# ------------------ LOAD MODEL ------------------
model = YOLO("best.pt")

# ------------------ SOUND SETUP ------------------
pygame.mixer.init()
alarm_on = False

def play_alarm():
    pygame.mixer.music.load("fire_alarm.mp3")
    pygame.mixer.music.play(-1)

def stop_alarm():
    pygame.mixer.music.stop()

# ------------------ GLOBAL VARIABLES ------------------
cap = None
running = False


# ------------------ START CAMERA ------------------
def start_camera():
    global cap, running
    cap = cv2.VideoCapture(1)
    running = True
    update_frame()

# ------------------ STOP CAMERA ------------------
def stop_camera():
    global running, cap, alarm_on
    running = False

    if cap:
        cap.release()

    if alarm_on:
        stop_alarm()

# ------------------ FRAME UPDATE ------------------
def update_frame():
    global alarm_on

    if not running:
        return

    ret, frame = cap.read()
    if not ret:
        return

    # YOLO Detection
    results = model(frame)
    annotated_frame = results[0].plot()

    fire_detected = False

    for box in results[0].boxes:
        cls_id = int(box.cls[0])
        conf = float(box.conf[0])  # Confidence added
        label = model.names[cls_id]

        # 🔥 Confidence threshold added
        if label == "fire" and conf > 0.35:
            fire_detected = True

    # Start Alarm
    if fire_detected and not alarm_on:
        alarm_on = True
        threading.Thread(target=play_alarm, daemon=True).start()

    # Stop Alarm
    if not fire_detected and alarm_on:
        alarm_on = False
        stop_alarm()

    # Convert frame for Tkinter
    rgb_frame = cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB)
    img = Image.fromarray(rgb_frame)
    imgtk = ImageTk.PhotoImage(image=img)

    camera_label.imgtk = imgtk
    camera_label.configure(image=imgtk)

    camera_label.after(10, update_frame)

# ------------------ TKINTER GUI ------------------
root = tk.Tk()
root.title("🔥 Fire Detection Alarm System")
root.geometry("800x600")

camera_label = tk.Label(root)
camera_label.pack()

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

start_btn = tk.Button(btn_frame, text="Start Detection", command=start_camera, width=20, bg="green", fg="white")
start_btn.grid(row=0, column=0, padx=10)

stop_btn = tk.Button(btn_frame, text="Stop Detection", command=stop_camera, width=20, bg="red", fg="white")
stop_btn.grid(row=0, column=1, padx=10)

root.mainloop()
