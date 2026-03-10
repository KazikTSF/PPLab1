import unittest

from Main import *


class UnitTests(unittest.TestCase):
    def testAddEmpty(self):
        v = add("")
        self.assertEqual(0, v)

    def testAddOne(self):
        v = add("1")
        self.assertEqual(1, v)

    def testAddTwo(self):
        v = add("1,2")
        self.assertEqual(3, v)

    def testAddTwoWithNewLine(self):
        v = add("1\n2")
        self.assertEqual(3, v)

    def testAddFive(self):
        v = add("1,2,3,4,5")
        self.assertEqual(15, v)

    def testAddFiveWithNewLine(self):
        v = add("1\n2,3,4,5")
        self.assertEqual(15, v)

    def testAddFiveWithWrongNewLine(self):
        with self.assertRaises(ValueError):
            add("12,3,4,5,\n")

    def testValueError(self):
        with self.assertRaises(ValueError):
            add("a,b")
