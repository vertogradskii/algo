class CircularQueue:
    def __init__(self, capacity=6, growable=False):
        if capacity < 1:
            raise ValueError("Ёмкость должна быть не меньше 1")
        self._data = [None] * capacity
        self._capacity = capacity
        self._head = 0
        self._size = 0
        self._growable = growable

    def __len__(self):
        return self._size

    def size(self):
        return self._size

    @property
    def capacity(self):
        return self._capacity

    @property
    def head(self):
        return self._head

    @property
    def tail(self):
        return (self._head + self._size) % self._capacity

    def is_empty(self):
        return self._size == 0

    def is_full(self):
        return self._size == self._capacity

    def _grow(self):
        new_data = [None] * (2 * self._capacity)
        for i in range(self._size):
            new_data[i] = self._data[(self._head + i) % self._capacity]
        self._data = new_data
        self._capacity *= 2
        self._head = 0

    def enqueue(self, value):
        if self.is_full():
            if not self._growable:
                raise OverflowError("Очередь переполнена")
            self._grow()
        self._data[self.tail] = value
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Очередь пуста: извлечение невозможно")
        value = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % self._capacity
        self._size -= 1
        return value

    def front(self):
        if self.is_empty():
            raise IndexError("Очередь пуста")
        return self._data[self._head]

    def clear(self):
        self._data = [None] * self._capacity
        self._head = 0
        self._size = 0

    def raw(self):
        return list(self._data)

    def __iter__(self):
        for i in range(self._size):
            yield self._data[(self._head + i) % self._capacity]

    def __repr__(self):
        return f"CircularQueue({list(self)}, head={self._head}, tail={self.tail})"
