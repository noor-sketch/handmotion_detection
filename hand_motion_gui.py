print("👋 Script started")

import cv2
import mediapipe as mp
import numpy as np
import customtkinter as ctk
import threading
import time

# --- Initialize MediaPipe ---
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

# --- Main App Class ---
class HandMotionApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Hand Motion Detector")
        self.geometry("400x400")
        ctk.set_appearance_mode("dark")

        self.running = False

        self.motion_path = []
        self.start_time = None
        self.fps = 0

        # UI Elements
        self.start_btn = ctk.CTkButton(self, text="Start Webcam", command=self.start_detection)
        self.start_btn.pack(pady=10)

        self.clear_btn = ctk.CTkButton(self, text="Clear Trail", command=self.clear_trail)
        self.clear_btn.pack(pady=10)

        self.status_label = ctk.CTkLabel(self, text="Status: Idle")
        self.status_label.pack(pady=10)

        self.fps_label = ctk.CTkLabel(self, text="FPS: 0")
        self.fps_label.pack(pady=10)

    def clear_trail(self):
        self.motion_path = []

    def start_detection(self):
        if not self.running:
            self.running = True
            self.start_btn.configure(text="Stop Webcam", command=self.stop_detection)
            self.status_label.configure(text="Status: Running")
            threading.Thread(target=self.run_hand_detection, daemon=True).start()
        else:
            self.stop_detection()

    def stop_detection(self):
        self.running = False
        self.start_btn.configure(text="Start Webcam", command=self.start_detection)
        self.status_label.configure(text="Status: Stopped")

    def run_hand_detection(self):
        cap = cv2.VideoCapture(0)

        with mp_hands.Hands(max_num_hands=4, min_detection_confidence=0.5) as hands:
            while self.running and cap.isOpened():
                start = time.time()
                success, frame = cap.read()
                if not success:
                    continue

                frame = cv2.flip(frame, 1)
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                results = hands.process(rgb)

                h, w, _ = frame.shape

                if results.multi_hand_landmarks:
                    for hand_landmarks in results.multi_hand_landmarks:
                        mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                        # Wrist landmark as reference
                        wrist = hand_landmarks.landmark[0]
                        cx, cy = int(wrist.x * w), int(wrist.y * h)
                        self.motion_path.append((cx, cy))
                        if len(self.motion_path) > 100:
                            self.motion_path.pop(0)

                        # Bounding box
                        x_coords = [int(p.x * w) for p in hand_landmarks.landmark]
                        y_coords = [int(p.y * h) for p in hand_landmarks.landmark]
                        x_min, y_min = min(x_coords), min(y_coords)
                        x_max, y_max = max(x_coords), max(y_coords)
                        cv2.rectangle(frame, (x_min, y_min), (x_max, y_max), (255, 0, 0), 2)

                        # Detect gestures
                        self.detect_gesture(hand_landmarks, frame)

                # Draw motion path
                for i in range(1, len(self.motion_path)):
                    cv2.line(frame, self.motion_path[i - 1], self.motion_path[i], (0, 255, 0), 2)

                # Calculate and show FPS
                end = time.time()
                self.fps = int(1 / (end - start))
                self.fps_label.configure(text=f"FPS: {self.fps}")

                cv2.imshow("Hand Motion Detection", frame)
                if cv2.waitKey(5) & 0xFF == ord('q'):
                    break

        cap.release()
        cv2.destroyAllWindows()
        self.stop_detection()

    def detect_gesture(self, hand_landmarks, frame):
        # Get tips of fingers
        tips_ids = [4, 8, 12, 16, 20]
        fingers_up = []

        # Thumb
        if hand_landmarks.landmark[tips_ids[0]].x < hand_landmarks.landmark[tips_ids[0] - 1].x:
            fingers_up.append(1)
        else:
            fingers_up.append(0)

        # Other fingers
        for id in range(1, 5):
            if hand_landmarks.landmark[tips_ids[id]].y < hand_landmarks.landmark[tips_ids[id] - 2].y:
                fingers_up.append(1)
            else:
                fingers_up.append(0)

        total_fingers = fingers_up.count(1)

        # Gesture Mapping
        gesture = ""
        if total_fingers == 0:
            gesture = "✊ Fist"
        elif total_fingers == 5:
            gesture = "🖐️ Open Palm"
        elif fingers_up == [0, 1, 1, 0, 0]:
            gesture = "✌️ Peace"
        elif fingers_up == [1, 0, 0, 0, 0]:
            gesture = "👍 Thumbs Up"

        if gesture:
            cv2.putText(frame, f"Gesture: {gesture}", (10, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)

            # Action triggers
            if gesture == "✊ Fist":
                print("⏸️ Fist detected: Pausing detection (but not stopping webcam)")
            elif gesture == "🖐️ Open Palm":
                self.clear_trail()
                print("🧹 Open palm: Trail cleared")
            elif gesture == "✌️ Peace":
                print("✌️ Peace detected")
            elif gesture == "👍 Thumbs Up":
                print("👍 Thumbs up detected — All good!")

# --- Run App ---
if __name__ == "__main__":
    app = HandMotionApp()
    app.mainloop()
