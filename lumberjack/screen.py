"""Screen capture, mouse clicks and the emergency stop key."""
import sys
import time

import numpy as np

from .vision import find_buttons


def enable_dpi_awareness():
    """Keep capture and mouse coordinates identical on scaled Windows displays."""
    if sys.platform != "win32":
        return
    import ctypes
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception:
        ctypes.windll.user32.SetProcessDPIAware()


class Screen:
    """Use as a context manager. Third party modules are imported lazily."""

    def __init__(self, monitor=1):
        self.monitor = monitor
        self.stopped = False

    def __enter__(self):
        enable_dpi_awareness()
        import mss
        import pyautogui
        from pynput import keyboard

        pyautogui.PAUSE = 0
        pyautogui.FAILSAFE = True
        self._pyautogui = pyautogui

        def on_press(key):
            if key == keyboard.Key.esc:
                self.stopped = True

        self._listener = keyboard.Listener(on_press=on_press)
        self._listener.start()
        self._sct = mss.mss()
        self._area = self._sct.monitors[self.monitor]
        return self

    def __exit__(self, *exc):
        stop = getattr(self._listener, "stop", None)
        if stop:
            stop()
        close = getattr(self._sct, "close", None)
        if close:
            close()

    def grab(self, box):
        left, top, width, height = box
        shot = self._sct.grab(
            {"left": left, "top": top, "width": width, "height": height})
        return np.array(shot)[:, :, :3]

    def click(self, point):
        self._pyautogui.click(int(point[0]), int(point[1]))

    def buttons(self):
        """Screen coordinates of the arrow buttons, or ``None``."""
        a = self._area
        found = find_buttons(
            self.grab((a["left"], a["top"], a["width"], a["height"])))
        if not found:
            return None
        return tuple((x + a["left"], y + a["top"]) for x, y in found)

    def wait_for_game(self):
        print("Waiting for the game... open it and press Play. (ESC = quit)")
        buttons = None
        while not buttons and not self.stopped:
            buttons = self.buttons()
            time.sleep(0.2)
        if self.stopped:
            return None
        time.sleep(0.4)  # let the opening animation finish
        buttons = self.buttons() or buttons
        print("Game found.")
        return buttons


def wait_until(moment):
    """Precise wait until a ``time.perf_counter()`` value."""
    while True:
        left = moment - time.perf_counter()
        if left <= 0:
            return
        if left > 0.002:
            time.sleep(left - 0.0015)
