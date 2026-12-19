# A robot arm with two joints, on paper.

from math import acos, atan2, cos, hypot, sin


# You give the angles, it tells you where the elbow and hand are.
def joints(l1, l2, q1, q2):
    """Angles in radians. q1 is measured from the World x axis, q2 from the direction of the upper arm."""
    elbow = (l1 * cos(q1), l1 * sin(q1))
    # The forearm turns together with the upper arm, so in the World its direction is q1 + q2.
    hand = (elbow[0] + l2 * cos(q1 + q2), elbow[1] + l2 * sin(q1 + q2))
    return [(0.0, 0.0), elbow, hand]


# The other way round: you give a point, it finds the angles.
def solve(l1, l2, x, y):
    """Returns (q1, q2), or None if the arm cannot reach the point. There are usually two answers, this is one."""
    # The law of cosines: the distance to the hand decides how much the elbow bends.
    bend = (x * x + y * y - l1 * l1 - l2 * l2) / (2 * l1 * l2)
    if abs(bend) > 1 + 1e-9:
        return None
    q2 = acos(max(-1.0, min(1.0, bend)))
    q1 = atan2(y, x) - atan2(l2 * sin(q2), l1 + l2 * cos(q2))
    return q1, q2


# Makes a picture of the arm.
def draw_svg(points, scale=100):
    reach = sum(hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(points, points[1:]))
    half = reach * scale + 20

    # In a picture y grows down, in the real world it grows up.
    dots = [(x * scale, -y * scale) for x, y in points]
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="500" height="500" '
             f'viewBox="{-half:.2f} {-half:.2f} {2 * half:.2f} {2 * half:.2f}">',
             '<rect x="-50%" y="-50%" width="100%" height="100%" fill="white"/>',
             f'<path d="M {-half:.2f} 0 H {half:.2f} M 0 {-half:.2f} V {half:.2f}" stroke="#ddd"/>']
    for (x1, y1), (x2, y2) in zip(dots, dots[1:]):
        parts.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
                     f'stroke="#3366aa" stroke-width="{half / 25:.2f}" stroke-linecap="round"/>')
    for x, y in dots:
        parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{half / 30:.2f}" fill="#dd7733"/>')
    return "\n".join(parts + ["</svg>", ""])
