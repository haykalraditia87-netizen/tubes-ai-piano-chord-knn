print("1. Memuat library...")
import cv2
import numpy as np
import pandas as pd
import mediapipe as mp
from collections import deque, Counter
from utils import normalize_landmarks
from guitar_synth import play_chord, stop_chord, close_audio

print("2. Membaca dataset...")
df = pd.read_csv("dataset_chord.csv")
X_train = df.drop("label", axis=1).values
y_train = df["label"].values

def predict_knn_manual(x_input, k=5):
    distances = np.sqrt(np.sum((X_train - x_input) ** 2, axis=1))
    k_indices = np.argsort(distances)[:k]
    k_nearest_labels = y_train[k_indices]
    most_common = Counter(k_nearest_labels).most_common(1)[0]
    return most_common[0], (most_common[1] / k)

print("3. Menyiapkan MediaPipe...")
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(
    max_num_hands=1,
    model_complexity=0,
    min_detection_confidence=0.65,
    min_tracking_confidence=0.55
)

print("4. Membuka webcam...")
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
if not cap.isOpened():
    print("GAGAL: Webcam tidak terbuka! Pastikan tidak dipakai aplikasi lain.")
    exit()

print("5. Webcam aktif! Tekan 'q' pada jendela kamera untuk keluar.")
history = deque(maxlen=3)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print("GAGAL membaca frame dari webcam.")
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    displayed_chord = "-"
    conf_text = ""

    if result.multi_hand_landmarks:
        hand_landmarks = result.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

        features = np.array(normalize_landmarks(hand_landmarks))
        chord, conf = predict_knn_manual(features, k=5)

        if conf >= 0.72:
            history.append(chord)
        else:
            history.append("Netral")

        most_common_chord, count = Counter(history).most_common(1)[0]
        
        if count >= 2:
            if most_common_chord != "Netral":
                displayed_chord = most_common_chord
                conf_text = f"({conf * 100:.0f}%)"
                play_chord(most_common_chord)
            else:
                displayed_chord = "-"
                stop_chord()
    else:
        history.clear()
        stop_chord()

    cv2.rectangle(frame, (10, 10), (310, 90), (25, 25, 35), -1)
    cv2.putText(frame, f"Piano: {displayed_chord}", (22, 58),
                cv2.FONT_HERSHEY_SIMPLEX, 1.3, (255, 200, 100), 3)
    cv2.putText(frame, conf_text, (235, 58),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 2)

    cv2.imshow("AI Virtual Piano Chord (Low-Latency)", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

close_audio()
cap.release()
cv2.destroyAllWindows()