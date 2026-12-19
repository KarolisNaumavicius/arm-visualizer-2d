# The examiner. Uses positions you can check with a pencil.

import math
import unittest
import xml.etree.ElementTree as ET

from arm2d import draw_svg, joints, solve

RIGHT = math.pi / 2


# Helper: compares two points.
class ArmTest(unittest.TestCase):
    def assertPoint(self, got, want):
        self.assertAlmostEqual(got[0], want[0], places=6)
        self.assertAlmostEqual(got[1], want[1], places=6)


# From angles to points.
class Forward(ArmTest):
    def check(self, q1, q2, elbow, hand):
        p = joints(2, 1, q1, q2)
        self.assertPoint(p[0], (0, 0))
        self.assertPoint(p[1], elbow)
        self.assertPoint(p[2], hand)

    def test_straight(self):
        self.check(0, 0, (2, 0), (3, 0))

    def test_only_shoulder(self):
        self.check(RIGHT, 0, (0, 2), (0, 3))  # the elbow angle is 0, but the hand still turned

    def test_only_elbow(self):
        self.check(0, RIGHT, (2, 0), (2, 1))

    def test_both(self):
        self.check(RIGHT, -RIGHT, (0, 2), (1, 2))


# The picture has the right parts and is not upside down.
class Draw(unittest.TestCase):
    def test_svg(self):
        root = ET.fromstring(draw_svg([(0, 0), (2, 0), (2, 1)]))
        tags = [e.tag.split("}")[-1] for e in root.iter()]
        self.assertEqual(tags[0], "svg")
        self.assertEqual((tags.count("line"), tags.count("circle")), (2, 3))

    def test_up_is_up(self):
        root = ET.fromstring(draw_svg([(0, 0), (0, 1)]))
        y = [float(e.get("cy")) for e in root.iter() if e.tag.endswith("circle")]
        self.assertLess(y[1], y[0])  # in SVG the y axis points down


# From a point back to angles.
class Inverse(ArmTest):
    def test_goes_back_to_the_same_point(self):
        for target in ((3, 0), (1, 0), (0, 2.5), (-1.5, 1.2), (1, -2), (-3, 0)):
            with self.subTest(target=target):
                q = solve(2, 1, *target)
                self.assertIsNotNone(q)
                self.assertPoint(joints(2, 1, *q)[2], target)

    def test_out_of_reach(self):
        self.assertIsNone(solve(2, 1, 3.1, 0))
        self.assertIsNone(solve(2, 1, 0.5, 0))  # too close


if __name__ == "__main__":
    unittest.main()
