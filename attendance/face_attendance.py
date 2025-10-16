# --- attendance/face_attendance.py ---
import cv2
import numpy as np
import tensorflow as tf
from datetime import datetime

model = tf.keras.models.load_model(f'models\keras.h5')

# Load labels
with open('models\labels.txt', 'r') as f:
    labels = [line.strip() for line in f.readlines()]

def predict_face(frame):
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        roi = frame[y:y+h, x:x+w]
        roi_resized = cv2.resize(roi, (224, 224)) / 255.0
        prediction = model.predict(np.expand_dims(roi_resized, axis=0))[0]
        label = labels[np.argmax(prediction)]
        confidence = np.max(prediction)

        return label, confidence
    return "Face not detected", 0

def run_attendance():
    cap = cv2.VideoCapture(0)
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        label, confidence = predict_face(frame)
        if label != "Face not detected" and confidence > 0.9:
            cv2.putText(frame, f"{label} - {confidence:.2f}", (30, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        else:
            cv2.putText(frame, "Face Not Detected", (30, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        cv2.imshow("Attendance", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
