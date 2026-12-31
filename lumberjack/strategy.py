"""Decision logic. No screen or input access, so it is fully testable."""
from .config import DANGER_Y, LOW_Y, STEP, TOLERANCE


def choose_side(branches, last_side):
    """Tap the side opposite to the lowest nearby branch."""
    near = [b for b in branches if DANGER_Y[0] <= b[1] <= DANGER_Y[1]]
    if not near:
        return last_side
    return "L" if near[-1][0] == "R" else "R"


def signature(branches):
    """The branches that are reliable for comparing two captures."""
    return [b for b in branches if 20 <= b[1] <= 235]


def same(a, b, tol=6):
    return len(a) == len(b) and all(
        x[0] == y[0] and abs(x[1] - y[1]) <= tol for x, y in zip(a, b))


def read_positions(branches):
    """``(side, position)`` per branch, or ``None`` while the tree is animating."""
    result = []
    for side, y in branches:
        if y > 225:  # falling piece
            continue
        p = round((y - LOW_Y) / STEP)
        if abs(y - (LOW_Y + p * STEP)) > TOLERANCE or not -4 <= p <= 1:
            return None
        result.append((side, p))
    if not result or len({p % 2 for _, p in result}) != 1:
        return None
    return result


class Tree:
    """Memory of the branches. Branch ``h`` restricts taps ``h+1`` and ``h+2``."""

    def __init__(self):
        self.known = {}

    def top(self):
        return max(self.known) if self.known else None

    def reset(self, positions, taps):
        self.known = {taps - p: side for side, p in positions}

    def matches(self, positions, n):
        """True if this capture does not contradict "the state after n taps"."""
        seen = {n - p: side for side, p in positions}
        top = self.top()
        if len({h % 2 for h in list(seen) + [top]}) != 1:
            return False
        if any(seen[h] != self.known.get(h) for h in seen if h <= top):
            return False
        # a branch that must be visible may not be missing
        return all(h in seen for h in self.known if n - 1 <= h <= n + 3)

    def update(self, positions, low, high):
        """Merge a capture that shows between ``low`` and ``high`` taps.

        Returns ``False`` if the capture does not fit the memory.
        """
        options = [n for n in range(low, high + 1) if self.matches(positions, n)]
        if not options:
            return False
        if len(options) == 1:  # learn new branches only when unambiguous
            top = self.top()
            for side, p in positions:
                if options[0] - p > top:
                    self.known[options[0] - p] = side
            for h in [h for h in self.known if h < options[0] - 12]:
                del self.known[h]
        return True

    def side_for(self, tap, last):
        """Safe side for tap number ``tap``; ``None`` if not yet known."""
        if not self.known or tap > self.top() + 2:
            return None
        branch = self.known.get(tap - 1) or self.known.get(tap - 2)
        if not branch:
            return last
        return "L" if branch == "R" else "R"


def interval_for(fill, fast, slow):
    """Seconds between taps: ``fast`` when time is low, ``slow`` when it is high."""
    if fill is None:
        return fast
    k = min(1.0, max(0.0, (fill - 0.35) / 0.35))
    return fast + (slow - fast) * k
