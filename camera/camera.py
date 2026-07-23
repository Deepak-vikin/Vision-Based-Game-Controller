import cv2
import numpy as np
class CameraError(Exception):

class Camera:
    def __init__(
        self,
        camera_index: int = 0,
        width: int = 1280,
        height: int = 720,
    ) -> None:

        self.camera_index: int = camera_index
        self.width: int = width
        self.height: int = height

        self._capture: cv2.VideoCapture | None = None


    def start(self) -> None:

        self._capture = cv2.VideoCapture(self.camera_index)

        if not self._capture.isOpened():
            raise CameraError(
                f"Failed to open webcam at index {self.camera_index}. "
                "Ensure the device is connected and not in use by another application."
            )

        self._capture.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self._capture.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)

    def get_frame(self) -> np.ndarray | None:
        
        if self._capture is None or not self._capture.isOpened():
            return None

        success, frame = self._capture.read()
        return frame if success else None

    def release(self) -> None:

        if self._capture is not None:
            self._capture.release()
            self._capture = None

        cv2.destroyAllWindows()
