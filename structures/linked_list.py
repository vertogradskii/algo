class Node:
    __slots__ = ("value", "next")

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def push_front(self, value):
        node = Node(value, self.head)
        self.head = node
        if self.tail is None:
            self.tail = node
        self._size += 1

    def push_back(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def insert(self, index, value):
        if not 0 <= index <= self._size:
            raise IndexError(f"Индекс {index} вне диапазона 0..{self._size}")
        if index == 0:
            self.push_front(value)
            return
        if index == self._size:
            self.push_back(value)
            return
        prev = self.head
        for _ in range(index - 1):
            prev = prev.next
        prev.next = Node(value, prev.next)
        self._size += 1

    def pop_front(self):
        if self.head is None:
            raise IndexError("Список пуст")
        node = self.head
        self.head = node.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return node.value

    def remove(self, value):
        prev = None
        cur = self.head
        while cur is not None:
            if cur.value == value:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                if cur is self.tail:
                    self.tail = prev
                self._size -= 1
                return True
            prev = cur
            cur = cur.next
        return False

    def find(self, value):
        cur = self.head
        index = 0
        while cur is not None:
            if cur.value == value:
                return index
            cur = cur.next
            index += 1
        return -1

    def get(self, index):
        if not 0 <= index < self._size:
            raise IndexError(f"Индекс {index} вне диапазона 0..{self._size - 1}")
        cur = self.head
        for _ in range(index):
            cur = cur.next
        return cur.value

    def reverse(self):
        prev = None
        cur = self.head
        self.tail = cur
        while cur is not None:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        self.head = prev

    def clear(self):
        self.head = self.tail = None
        self._size = 0

    def __iter__(self):
        cur = self.head
        while cur is not None:
            yield cur.value
            cur = cur.next

    def __repr__(self):
        return "LinkedList(" + " -> ".join(map(repr, self)) + ")"
