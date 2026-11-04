class DNode:
    __slots__ = ("value", "prev", "next")

    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class Deque:
    def __init__(self):
        self.front = None
        self.back = None
        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def push_front(self, value):
        node = DNode(value)
        if self.front is None:
            self.front = self.back = node
        else:
            node.next = self.front
            self.front.prev = node
            self.front = node
        self._size += 1

    def push_back(self, value):
        node = DNode(value)
        if self.back is None:
            self.front = self.back = node
        else:
            node.prev = self.back
            self.back.next = node
            self.back = node
        self._size += 1

    def pop_front(self):
        if self.front is None:
            raise IndexError("Дек пуст")
        node = self.front
        self.front = node.next
        if self.front is None:
            self.back = None
        else:
            self.front.prev = None
        self._size -= 1
        return node.value

    def pop_back(self):
        if self.back is None:
            raise IndexError("Дек пуст")
        node = self.back
        self.back = node.prev
        if self.back is None:
            self.front = None
        else:
            self.back.next = None
        self._size -= 1
        return node.value

    def peek_front(self):
        if self.front is None:
            raise IndexError("Дек пуст")
        return self.front.value

    def peek_back(self):
        if self.back is None:
            raise IndexError("Дек пуст")
        return self.back.value

    def clear(self):
        self.front = self.back = None
        self._size = 0

    def __iter__(self):
        cur = self.front
        while cur is not None:
            yield cur.value
            cur = cur.next

    def __repr__(self):
        return "Deque(" + " <-> ".join(map(repr, self)) + ")"
