# 2D arm visualizer

Python, no extra packages

A robot arm with two joints. Give it angles and it shows where the hand is. Give it a point and it finds the angles.

![The arm at 45 and -60 degrees](arm.svg)

    $ python3 src/main.py --angles 45 -60
    angles  shoulder 45.0  elbow -60.0
    elbow   x 1.414  y 1.414
    hand    x 2.380  y 1.155
    picture arm.svg

    $ python3 src/main.py --reach 1 2
    angles  shoulder 36.9  elbow 90.0
    elbow   x 1.600  y 1.200
    hand    x 1.000  y 2.000
    picture arm.svg

Other arm lengths: `--arm 0.3 0.25`

## The idea
The elbow angle is measured in the Local Frame of the upper arm. When the shoulder moves, the forearm moves too, even if the elbow stays still. So in the World Frame the forearm points at `shoulder + elbow`.

Finding the angles from a point is harder, because there are usually two answers: elbow up and elbow down. This code always returns the one with a positive elbow angle.

## Tests
    make test

## About
Built with AI help. I'm using it to learn and extend it.

Licence: [MIT](LICENSE)
