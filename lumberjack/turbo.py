"""Turbo mode (experimental): tap ahead from memory and verify in parallel."""
import time
from collections import deque

from .screen import Screen
from .strategy import Tree, interval_for, read_positions
from .vision import find_branches, time_left, tree_box


def run(target=1000, fast=55, slow=85, lag=150, monitor=1):
    """``fast``/``slow``: tap interval in ms. ``lag``: maximum display delay in ms."""
    fast, slow, lag = fast / 1000, slow / 1000, lag / 1000
    with Screen(monitor) as screen:
        buttons = screen.wait_for_game()
        if not buttons:
            return
        box = tree_box(buttons)

        tree = Tree()
        sent_at = deque(maxlen=64)
        sent, side, bad, resyncs = 0, "R", 0, 0
        fill, next_tap, verify_at = None, 0.0, 20
        began = good = time.perf_counter()

        while sent < target and not screen.stopped:
            now = time.perf_counter()

            # 1) tap if the safe side is known. Every 20 taps pause and verify,
            #    so that a dropped click gets noticed.
            verifying = sent >= verify_at
            choice = None if verifying else tree.side_for(sent + 1, side)
            if choice and now >= next_tap:
                side = choice
                screen.click(buttons[0 if side == "L" else 1])
                clicked = time.perf_counter()
                sent += 1
                sent_at.append(clicked)
                next_tap = clicked + interval_for(fill, fast, slow)

            # 2) look at the screen
            taken = time.perf_counter()
            roi = screen.grab(box)
            positions = read_positions(find_branches(roi))
            level = time_left(roi)
            fill = level if level is not None else fill

            if positions:
                recent = sum(1 for t in sent_at if t > taken - lag)
                if not tree.known:
                    if recent == 0:
                        tree.reset(positions, sent)
                elif tree.update(positions, sent - recent, sent):
                    bad, good = 0, taken
                    if verifying and recent == 0:
                        verify_at = sent + 20
                elif recent == 0:
                    bad += 1
                    if bad >= 3:  # out of sync: start again and slow down a little
                        tree.reset(positions, sent)
                        bad, resyncs = 0, resyncs + 1
                        fast, slow = fast * 1.1, slow * 1.1

            if sent and sent % 20 == 0:
                print(f"\r{sent:5d}  time={int((fill or 0) * 100):3d}%",
                      end="", flush=True)

            if time.perf_counter() - max(good, sent_at[-1] if sent_at else began) > 1.0:
                if not screen.buttons():
                    print("\nGame over, or the window is not visible.")
                    break
                tree.known.clear()
                good = time.perf_counter()

        spent = time.perf_counter() - began
        print(f"\nTaps: {sent} | {sent / spent:.1f} taps/s | resyncs: {resyncs}")
