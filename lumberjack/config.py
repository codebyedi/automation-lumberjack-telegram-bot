"""Geometry of the game in reference units.

All values are relative to a reference layout in which the centres of the two
arrow buttons are ``BASE_D`` pixels apart. Screen captures are rescaled to it.
"""

BASE_D = 136
ROI_W, ROI_H = 400, 260                  # tree region
ROI_TOP = 438                            # region top -> button centre line
DANGER_Y = (145, 230)                    # a branch here hits on the next tap
COLUMNS = {"L": (90, 170), "R": (230, 310)}
STEP = 41.25                             # tree movement per tap
LOW_Y = 165                              # branch height of position zero
TOLERANCE = 7                            # larger error means "still animating"
