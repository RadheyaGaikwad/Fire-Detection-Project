import cv2
from ultralytics import YOLO
import pygame
import threading

# -----------------------------
# Load YOLO Model
# -----------------------------
model = YOLO("best.pt")

# -----------------------------
# Initialize pygame mixer
# -----------------------------
pygame.mixer.init()

# 🔥 CHANGE 1: Load alarm sound ONLY ONCE (performance improvement)
pygame.mixer.music.load("fire_alarm.mp3")

alarm_on = False

# 🔥 CHANGE 2: Set confidence threshold
CONF_THRESHOLD = 0.30   # You can adjust later


def play_alarm():
    # 🔥 CHANGE 3: Loop alarm continuously (-1)
    pygame.mixer.music.play(-1)


def stop_alarm():
    pygame.mixer.music.stop()


# -----------------------------
# Start Webcam
# -----------------------------
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run YOLO detection
    results = model(frame)
    annotated_frame = results[0].plot()

    fire_detected = False

    # -----------------------------
    # Check detections
    # -----------------------------
    for box in results[0].boxes:
        cls_id = int(box.cls[0])
        label = model.names[cls_id]

        # 🔥 CHANGE 4: Extract confidence value
        confidence = float(box.conf[0])

        # 🔥 CHANGE 5: Apply confidence threshold
        if label == "fire" and confidence > CONF_THRESHOLD:
            fire_detected = True

            # Optional debug print
            print(f"Fire detected with confidence: {confidence:.2f}")

    # -----------------------------
    # Start alarm
    # -----------------------------
    if fire_detected and not alarm_on:
        alarm_on = True

        # 🔥 CHANGE 6: Prevent multiple threads
        threading.Thread(target=play_alarm, daemon=True).start()

    # -----------------------------
    # Stop alarm
    # -----------------------------
    if not fire_detected and alarm_on:
        alarm_on = False
        stop_alarm()

    cv2.imshow("Fire Detection", annotated_frame)

    # Press ESC to exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
