import unittest
from my_stack_int import MyStackInt


class TestMyStackInt(unittest.TestCase):

    def test_push_and_max(self):
        stack = MyStackInt()

        stack.push(3)
        self.assertEqual(stack.max(), 3)

        stack.push(5)
        self.assertEqual(stack.max(), 5)

        stack.push(1)
        self.assertEqual(stack.max(), 5)

    def test_pop(self):
        s = MyStackInt()

        s.push(1)
        s.push(2)
        s.push(3)

        self.assertEqual(s.pop(), 3)
        self.assertEqual(s.pop(), 2)
        self.assertEqual(s.pop(), 1)

    def test_max_after_pop(self):
        stack = MyStackInt()

        stack.push(3)
        stack.push(7)
        stack.push(2)

        self.assertEqual(stack.max(), 7)

        stack.pop()
        self.assertEqual(stack.max(), 7)

        stack.pop()
        self.assertEqual(stack.max(), 3)

    def test_pop_empty(self):
        stack = MyStackInt()

        with self.assertRaises(IndexError):
            stack.pop()

    def test_max_empty(self):
        stack = MyStackInt()

        with self.assertRaises(IndexError):
            stack.max()

    def test_duplicate_max(self):
        stack = MyStackInt()

        stack.push(5)
        stack.push(5)
        stack.push(3)
        self.assertEqual(stack.max(), 5)
        stack.pop()
        self.assertEqual(stack.max(), 5)
        stack.pop()
        self.assertEqual(stack.max(), 5)


if __name__ == "__main__":
    unittest.main()
