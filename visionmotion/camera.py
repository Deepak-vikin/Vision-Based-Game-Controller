import cv2


class CameraStream:
    def __init__(self, camera_index: int = 0):
        self.camera_index = camera_index
        self.capture = cv2.VideoCapture(self.camera_index)
        if not self.capture.isOpened():
            raise RuntimeError(f"Unable to open camera index {self.camera_index}")

    def read(self):
        success, frame = self.capture.read()
        if not success:
            return None
        return frame

    def release(self):
        self.capture.release()
