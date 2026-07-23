from pynput.keyboard import Controller, KeyCode


class KeyboardInputController:
    """Translates movement directions into keyboard presses."""

    def __init__(self, key_mapping=None):
        self._keyboard = Controller()
        self._active_key = None
        self._key_mapping = key_mapping or {
            "up": "w",
            "down": "s",
            "left": "a",
            "right": "d",
        }

    def _to_key(self, key_value: str):
        return KeyCode.from_char(key_value)

    def set_direction(self, direction):
        target_key = self._to_key(self._key_mapping[direction]) if direction in self._key_mapping else None

        if self._active_key == target_key:
            return

        if self._active_key is not None:
            self._keyboard.release(self._active_key)
            self._active_key = None

        if target_key is not None:
            self._keyboard.press(target_key)
            self._active_key = target_key

    def stop(self):
        if self._active_key is not None:
            self._keyboard.release(self._active_key)
            self._active_key = None
