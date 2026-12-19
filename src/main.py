# Moves the arm from the terminal and saves a picture.

import argparse
import sys
from math import degrees, radians

from arm2d import draw_svg, joints, solve


def length(text):
    value = float(text)
    if not 0 < value < 1e6:
        raise argparse.ArgumentTypeError("must be bigger than 0")
    return value


def main():
    p = argparse.ArgumentParser(description="A robot arm with two joints.")
    how = p.add_mutually_exclusive_group(required=True)
    how.add_argument("--angles", nargs=2, type=float, metavar=("SHOULDER", "ELBOW"), help="in degrees")
    how.add_argument("--reach", nargs=2, type=float, metavar=("X", "Y"), help="put the hand at this point")
    p.add_argument("--arm", nargs=2, type=length, default=(2, 1), metavar=("UPPER", "FOREARM"), help="lengths, normally 2 1")
    p.add_argument("-o", "--output", default="arm.svg", help="picture file, normally arm.svg")
    args = p.parse_args()

    if args.angles:
        q1, q2 = (radians(a) for a in args.angles)
    else:
        found = solve(*args.arm, *args.reach)
        if found is None:
            print("The arm cannot reach this point.", file=sys.stderr)
            return 1
        q1, q2 = found

    points = joints(*args.arm, q1, q2)
    print(f"angles  shoulder {degrees(q1):.1f}  elbow {degrees(q2):.1f}")
    for name, (x, y) in zip(("elbow", "hand"), points[1:]):
        print(f"{name:<6}  x {x:.3f}  y {y:.3f}")
    try:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(draw_svg(points))
    except OSError as e:
        print(f"{args.output}: {e.strerror}", file=sys.stderr)
        return 1
    print("picture", args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
