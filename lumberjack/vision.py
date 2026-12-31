"""Computer vision: find the game, the branches and the time bar."""
import cv2
import numpy as np

from .config import BASE_D, COLUMNS, ROI_H, ROI_TOP, ROI_W


def find_buttons(img):
    """Locate the two round arrow buttons.

    Returns ``((x_left, y), (x_right, y))`` or ``None``.
    """
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, (10, 55, 130), (25, 210, 255))
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    circles = []
    for c in contours:
        x, y, w, h = cv2.boundingRect(c)
        if w < 40 or not 0.9 < w / h < 1.1:
            continue
        if cv2.contourArea(cv2.convexHull(c)) / (w * h) < 0.72:  # circle ~ 0.785
            continue
        circles.append((x + w / 2, y + h / 2, w))
    circles.sort()
    for i, (x1, y1, w1) in enumerate(circles):
        for x2, y2, w2 in circles[i + 1:]:
            if (abs(w1 - w2) < 0.08 * w1 and abs(y1 - y2) < 0.08 * w1
                    and 1.2 < (x2 - x1) / w1 < 1.55):
                return (x1, y1), (x2, y2)
    return None


def tree_box(buttons):
    """Screen rectangle ``(left, top, width, height)`` of the tree."""
    (x1, y1), (x2, _) = buttons
    s = (x2 - x1) / BASE_D
    cx = (x1 + x2) / 2
    return (int(round(cx - ROI_W / 2 * s)), int(round(y1 - ROI_TOP * s)),
            int(round(ROI_W * s)), int(round(ROI_H * s)))


def _normalise(roi):
    return cv2.resize(roi, (ROI_W, ROI_H), interpolation=cv2.INTER_AREA)


def find_branches(roi):
    """Branches as ``(side, height)`` pairs, detected by the colour of the leaves."""
    hsv = cv2.cvtColor(_normalise(roi), cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, (32, 90, 100), (48, 220, 235))
    found = []
    for side, (a, b) in COLUMNS.items():
        n, _, stats, cents = cv2.connectedComponentsWithStats(mask[:, a:b])
        found += [(side, int(cents[i][1])) for i in range(1, n) if stats[i, 4] > 350]
    return sorted(found, key=lambda t: t[1])


def time_left(roi):
    """Fill ratio of the time bar (0..1), or ``None`` if it is not visible."""
    bar = cv2.cvtColor(_normalise(roi)[11:22, 162:239], cv2.COLOR_BGR2HSV)
    green = cv2.inRange(bar, (32, 90, 80), (65, 255, 230))
    columns = np.where((green > 0).sum(axis=0) >= 4)[0]
    if len(columns) == 0:
        return None
    return min(1.0, (columns[-1] + 1) / 73)
