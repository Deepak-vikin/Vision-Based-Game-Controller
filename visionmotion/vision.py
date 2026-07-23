import cv2
import mediapipe as mp


class HandLandmarkDetector:
    def __init__(self, max_num_hands: int = 1, min_detection_confidence: float = 0.5):
        self._mp_hands = mp.solutions.hands
        self._hands = self._mp_hands.Hands(
            max_num_hands=max_num_hands,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=0.5,
        )
        self._drawer = mp.solutions.drawing_utils

    def process(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self._hands.process(rgb)
        return results

    def draw(self, frame, hand_landmarks):
        self._drawer.draw_landmarks(
            frame,
            hand_landmarks,
            self._mp_hands.HAND_CONNECTIONS,
        )

    def close(self):
        self._hands.close()
