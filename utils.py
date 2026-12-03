import numpy as np

def normalize_landmarks(hand_landmarks):
    coords = np.array([[lm.x, lm.y] for lm in hand_landmarks.landmark])
    wrist = coords[0]
    relative_coords = coords - wrist
    max_distance = np.max(np.linalg.norm(relative_coords, axis=1))
    if max_distance > 0:
        normalized_coords = relative_coords / max_distance
    else:
        normalized_coords = relative_coords
    return normalized_coords.flatten().tolist()