"""Classic mode: look, tap, wait until the tree settles, repeat."""
import time

from .screen import Screen, wait_until
from .strategy import choose_side, same, signature
from .vision import find_branches, tree_box


def run(target=100, speed=30000, stable=35, monitor=1):
    """``speed``: extra pause per tap (microseconds). ``stable``: milliseconds."""
    with Screen(monitor) as screen:
        buttons = screen.wait_for_game()
        if not buttons:
            return
        box = tree_box(buttons)

        side, taps, misses = "R", 0, 0
        branches = find_branches(screen.grab(box))
        began = time.perf_counter()
        while taps < target and not screen.stopped:
            side = choose_side(branches, side)
            before = signature(branches)
            screen.click(buttons[0 if side == "L" else 1])
            taps += 1
            print(f"\r{taps:5d}  {side}", end="", flush=True)

            start = since = time.perf_counter()
            last, moved = before, False
            while time.perf_counter() - start < 0.6:
                branches = find_branches(screen.grab(box))
                now = signature(branches)
                if not same(now, last):
                    last, since = now, time.perf_counter()
                moved = not same(now, before, tol=15)
                if moved and time.perf_counter() - since >= stable / 1000:
                    break
                time.sleep(0.004)

            if moved:
                misses = 0
            else:  # tap not registered, or the game is over
                taps -= 1
                misses += 1
                if misses >= 3 or not screen.buttons():
                    print("\nGame over, or the window is not visible.")
                    break
            wait_until(time.perf_counter() + speed / 1_000_000)

        spent = time.perf_counter() - began
        print(f"\nTaps: {taps} | {taps / spent:.1f} taps/s")
