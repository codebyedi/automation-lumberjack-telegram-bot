"""A tiny stand-in for the game drawn with plain shapes (no game assets)."""
import random
import time

import cv2
import numpy as np


def bgr(h, s, v):
    pixel = np.uint8([[[h, s, v]]])
    return tuple(int(c) for c in cv2.cvtColor(pixel, cv2.COLOR_HSV2BGR)[0, 0])


GREEN, TAN = bgr(40, 150, 180), bgr(18, 120, 230)


class FakeGame:
    def __init__(self, seed=0, delay=0.0):
        rng = random.Random(seed)
        self.sides = [None] + [rng.choice("LR") for _ in range(1000)]
        self.delay, self.clicks, self.taps, self.dead = delay, [], 0, False

    def _height(self, i, taps):
        return 84 + taps * 41.25 - (i - 1) * 82.5

    def frame(self):
        now = time.perf_counter()
        shown = sum(1 for t in self.clicks if now - t >= self.delay)
        img = np.full((720, 1280, 3), 255, np.uint8)
        if not self.dead:
            for x in (296, 432):
                cv2.circle(img, (x, 555), 50, TAN, -1)
            cv2.rectangle(img, (326, 128), (379, 138), bgr(48, 150, 170), -1)
            for i in range(1, len(self.sides)):
                y = int(self._height(i, shown))
                if 0 < y < 215:
                    x = 164 + (130 if self.sides[i] == "L" else 270)
                    cv2.ellipse(img, (x, 117 + y), (40, 13), 0, 0, 360, GREEN, -1)
        return img

    def click(self, x, y):
        if self.dead:
            return
        side = "L" if x < 364 else "R"
        self.taps += 1
        self.clicks.append(time.perf_counter())
        for i in range(1, len(self.sides)):
            if 188 <= self._height(i, self.taps) <= 228 and self.sides[i] == side:
                self.dead = True
