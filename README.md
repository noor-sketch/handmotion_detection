🖐️ Hand Motion Detection App

A real-time hand motion and gesture detection app built with OpenCV, MediaPipe, and CustomTkinter.
This application uses your webcam to track hand movements, draw motion trails, and recognize basic gestures like ✊ Fist, 🖐️ Open Palm, ✌️ Peace, and 👍 Thumbs Up.

🚀 Features

🎥 Real-time webcam hand tracking

✨ Motion path drawing with trails

📦 Bounding box detection around detected hands

🤟 Gesture recognition for:

✊ Fist

🖐️ Open Palm

✌️ Peace

👍 Thumbs Up

🧹 One-click Clear Trail button

🌙 Dark-themed GUI with CustomTkinter

📊 Live FPS counter

🛠️ Installation

Clone the repository

Create a virtual environment (recommended)

python -m venv venv
source venv/bin/activate    # On Linux/Mac
venv\Scripts\activate       # On Windows


Install dependencies

pip install opencv-python mediapipe numpy customtkinter

▶️ Usage

Run the script:

python app.py


Click Start Webcam to begin detection

Press Stop Webcam to stop detection

Click Clear Trail to remove motion history

Press q in the OpenCV window to quit

✋ Gesture Mapping
Gesture	Action / Meaning
✊ Fist	Prints pause action in console
🖐️ Open Palm	Clears trail
✌️ Peace	Console logs "Peace detected"
👍 Thumbs Up	Console logs "All good!"
📸 Demo

(Add a screenshot or GIF of the app here once you run it)

📂 Project Structure
hand-motion-detection/
│── app.py              # Main application script
│── README.md           # Project documentation
│── requirements.txt    # Dependencies

📜 Requirements File

Create a requirements.txt for easy installation:

opencv-python
mediapipe
numpy
customtkinter

🙌 Acknowledgements

MediaPipe Hands
 for hand landmark detection

CustomTkinter
 for the modern dark-themed GUI
