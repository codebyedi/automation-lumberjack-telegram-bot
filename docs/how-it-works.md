# How it works

## 1. Finding the game
The screen is searched for two tan circles of equal size on one line: the arrow
buttons. Their distance gives the scale, so every other measurement follows.

## 2. Reading the tree
The area above the buttons is rescaled to a 400x260 reference image. Leaf-green
blobs left and right of the trunk are branches.

## 3. The rule
Each tap moves the player to that side and drops the tree by half the distance
between two branches. The safe tap is always **opposite to the lowest nearby
branch**, so every branch decides two taps.

## 4. Classic mode
Tap, wait until the tree has moved and is still, then decide again.

## 5. Turbo mode
Branches are stored by their absolute tap number, so the bot can tap ahead.
Each capture is matched against the memory to learn new branches. Every 20 taps
it pauses to verify, and it resynchronises if a click was lost. A single lost
click can still end a run before it is noticed.

```
screen -> vision.py -> strategy.py -> screen.py (click)
```
