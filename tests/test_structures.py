import unittest

from structures import CircularQueue, Deque, DynamicArray, LinkedList, Stack


class TestDynamicArray(unittest.TestCase):
    def test_append_and_resize(self):
        arr = DynamicArray()
        for i in range(9):
            arr.append(i)
        self.assertEqual(list(arr), list(range(9)))
        self.assertEqual(arr.capacity, 16)
        self.assertEqual(arr.resize_count, 4)

    def test_insert_remove(self):
        arr = DynamicArray()
        for v in [1, 2, 4]:
            arr.append(v)
        arr.insert(2, 3)
        self.assertEqual(list(arr), [1, 2, 3, 4])
        self.assertEqual(arr.remove_at(0), 1)
        self.assertEqual(list(arr), [2, 3, 4])
        self.assertEqual(arr.index_of(4), 2)
        self.assertEqual(arr.index_of(99), -1)

    def test_errors(self):
        arr = DynamicArray()
        with self.assertRaises(IndexError):
            arr.get(0)
        with self.assertRaises(IndexError):
            arr.pop()


class TestStack(unittest.TestCase):
    def test_cormen_10_1_1(self):
        s = Stack(capacity=6, fixed=True)
        s.push(4)
        s.push(1)
        s.push(3)
        self.assertEqual(s.pop(), 3)
        s.push(8)
        self.assertEqual(s.pop(), 8)
        self.assertEqual(list(s), [4, 1])
        self.assertEqual(s.peek(), 1)

    def test_empty_and_overflow(self):
        s = Stack(capacity=2, fixed=True)
        with self.assertRaises(IndexError):
            s.pop()
        s.push(1)
        s.push(2)
        with self.assertRaises(OverflowError):
            s.push(3)


class TestCircularQueue(unittest.TestCase):
    def test_cormen_10_1_3(self):
        q = CircularQueue(6)
        for v in (4, 1, 3):
            q.enqueue(v)
        self.assertEqual(q.dequeue(), 4)
        q.enqueue(8)
        self.assertEqual(q.dequeue(), 1)
        self.assertEqual(list(q), [3, 8])
        self.assertEqual((q.head, q.tail), (2, 4))

    def test_wrap_around(self):
        q = CircularQueue(3)
        for v in (1, 2, 3):
            q.enqueue(v)
        q.dequeue()
        q.enqueue(4)
        self.assertEqual(q.raw(), [4, 2, 3])
        self.assertEqual(list(q), [2, 3, 4])
        with self.assertRaises(OverflowError):
            q.enqueue(5)

    def test_growable(self):
        q = CircularQueue(2, growable=True)
        for v in range(5):
            q.enqueue(v)
        self.assertEqual(list(q), [0, 1, 2, 3, 4])
        self.assertEqual(q.capacity, 8)


class TestLinkedList(unittest.TestCase):
    def test_operations(self):
        ll = LinkedList()
        ll.push_back(2)
        ll.push_front(1)
        ll.push_back(4)
        ll.insert(2, 3)
        self.assertEqual(list(ll), [1, 2, 3, 4])
        self.assertEqual(ll.find(3), 2)
        self.assertTrue(ll.remove(4))
        self.assertEqual(ll.tail.value, 3)
        self.assertFalse(ll.remove(99))
        ll.reverse()
        self.assertEqual(list(ll), [3, 2, 1])
        self.assertEqual((ll.head.value, ll.tail.value), (3, 1))
        self.assertEqual(ll.pop_front(), 3)
        self.assertEqual(len(ll), 2)


class TestDeque(unittest.TestCase):
    def test_both_ends(self):
        d = Deque()
        d.push_back(2)
        d.push_front(1)
        d.push_back(3)
        self.assertEqual(list(d), [1, 2, 3])
        self.assertEqual(d.pop_back(), 3)
        self.assertEqual(d.pop_front(), 1)
        self.assertEqual(d.pop_front(), 2)
        self.assertTrue(d.is_empty())
        with self.assertRaises(IndexError):
            d.pop_back()


if __name__ == "__main__":
    unittest.main()
