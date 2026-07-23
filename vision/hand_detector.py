import cv2
import numpy as np
import mediapipe as mp
class HandDetector:
    """Detects hands in video frames using MediaPipe Hands.

    Responsible only for detection and landmark extraction.
    Does not perform motion analysis or keyboard control.
    """

    def __init__(
        self,
        static_image_mode: bool = False,
        max_num_hands: int = 1,
        min_detection_confidence: float = 0.7,
        min_tracking_confidence: float = 0.5,
    ) -> None:
        """Initialise the MediaPipe Hands solution.

        Args:
            static_image_mode:       Treat each frame independently if True.
            max_num_hands:           Maximum number of hands to detect.
            min_detection_confidence: Minimum confidence for detection.
            min_tracking_confidence:  Minimum confidence for tracking.
        """
        self._mp_hands = mp.solutions.hands
        self._mp_drawing = mp.solutions.drawing_utils
        self._mp_drawing_styles = mp.solutions.drawing_styles

        self._hands = self._mp_hands.Hands(
            static_image_mode=static_image_mode,
            max_num_hands=max_num_hands,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
        )

    def process(self, frame: np.ndarray):
        """Run hand detection on a BGR frame.

        Args:
            frame: A BGR numpy array from OpenCV.

        Returns:
            The MediaPipe results object containing detected hands.
        """
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        return self._hands.process(rgb_frame)

    def draw_landmarks(self, frame: np.ndarray, results) -> np.ndarray:
        """Draw detected hand landmarks and connections onto a frame.

        Args:
            frame:   The original BGR frame to annotate.
            results: The MediaPipe results from process().

        Returns:
            The annotated frame with landmarks drawn.
        """
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                self._mp_drawing.draw_landmarks(
                    frame,
                    hand_landmarks,
                    self._mp_hands.HAND_CONNECTIONS,
                    self._mp_drawing_styles.get_default_hand_landmarks_style(),
                    self._mp_drawing_styles.get_default_hand_connections_style(),
                )
        return frame

    def get_landmarks(self, results) -> list[list[dict[str, float]]]:
        """Extract landmark coordinates from MediaPipe results.

        Args:
            results: The MediaPipe results from process().

        Returns:
            A list of hands, where each hand is a list of 21 landmark
            dictionaries with keys "id", "x", "y", and "z".
            Returns an empty list if no hands are detected.
        """
        all_hands: list[list[dict[str, float]]] = []

        if not results.multi_hand_landmarks:
            return all_hands

        for hand_landmarks in results.multi_hand_landmarks:
            hand: list[dict[str, float]] = []
            for idx, landmark in enumerate(hand_landmarks.landmark):
                hand.append({
                    "id": idx,
                    "x": landmark.x,
                    "y": landmark.y,
                    "z": landmark.z,
                })
            all_hands.append(hand)

        return all_hands
