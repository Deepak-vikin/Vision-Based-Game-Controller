import cv2

from .camera import CameraStream
from .input_controller import KeyboardInputController
from .motion import MotionDirectionTracker
from .vision import HandLandmarkDetector


class VisionMotionApp:
    def __init__(self, camera_index: int = 0):
        self.camera = CameraStream(camera_index=camera_index)
        self.detector = HandLandmarkDetector()
        self.motion_tracker = MotionDirectionTracker()
        self.input_controller = KeyboardInputController()

    def run(self):
        try:
            while True:
                frame = self.camera.read()
                if frame is None:
                    continue

                frame = cv2.flip(frame, 1)
                results = self.detector.process(frame)
                direction = None

                if results.multi_hand_landmarks:
                    hand_landmarks = results.multi_hand_landmarks[0]
                    self.detector.draw(frame, hand_landmarks)
                    index_tip = hand_landmarks.landmark[8]
                    direction = self.motion_tracker.update(index_tip.x, index_tip.y)

                self.input_controller.set_direction(direction)

                if direction:
                    cv2.putText(
                        frame,
                        f"Direction: {direction}",
                        (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 255, 0),
                        2,
                    )

                cv2.imshow("VisionMotion", frame)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
        finally:
            self.input_controller.stop()
            self.detector.close()
            self.camera.release()
            cv2.destroyAllWindows()
