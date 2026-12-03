import cv2
import csv
import os
import mediapipe as mp
from utils import normalize_landmarks

KEY_TO_CHORD = {
    ord('c'): 'C',
    ord('g'): 'G',
    ord('a'): 'Am',
    ord('f'): 'F',
    ord('e'): 'Em',
    ord('d'): 'D',
    ord('n'): 'Netral'
}

CSV_FILE = "dataset_chord.csv"

if not os.path.exists(CSV_FILE):
    header = ["label"] + [f"f_{i}" for i in range(42)]
    with open(CSV_FILE, mode="w", newline="") as f:
        csv.writer(f).writerow(header)

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)
sample_counts = {chord: 0 for chord in KEY_TO_CHORD.values()}

print("Tahan tombol c, g, a, f, e, d, atau n untuk merekam. Tekan 'q' untuk keluar.")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            if key in KEY_TO_CHORD:
                chord_label = KEY_TO_CHORD[key]
                features = normalize_landmarks(hand_landmarks)
                with open(CSV_FILE, mode="a", newline="") as f:
                    csv.writer(f).writerow([chord_label] + features)
                sample_counts[chord_label] += 1
                cv2.putText(frame, f"MEREKAM: {chord_label}", (10, 40),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    y_offset = 80
    for chord, count in sample_counts.items():
        cv2.putText(frame, f"{chord}: {count}", (10, y_offset),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        y_offset += 25

    cv2.imshow("Rekam Dataset Gestur Chord", frame)

cap.release()
cv2.destroyAllWindows()
