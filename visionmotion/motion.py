from collections import deque


class MotionDirectionTracker:
    """Tracks hand movement direction from normalized landmark coordinates."""

    def __init__(self, history_size: int = 5, movement_threshold: float = 0.03):
        self._points = deque(maxlen=history_size)
        self._movement_threshold = movement_threshold

    def update(self, x: float, y: float):
        self._points.append((x, y))
        if len(self._points) < 2:
            return None

        start_x, start_y = self._points[0]
        end_x, end_y = self._points[-1]
        delta_x = end_x - start_x
        delta_y = end_y - start_y

        if abs(delta_x) < self._movement_threshold and abs(delta_y) < self._movement_threshold:
            return None

        if abs(delta_x) > abs(delta_y):
            return "right" if delta_x > 0 else "left"
        return "down" if delta_y > 0 else "up"
