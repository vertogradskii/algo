class DynamicArray:
    def __init__(self, capacity=1):
        if capacity < 1:
            raise ValueError("Ёмкость должна быть не меньше 1")
        self._capacity = capacity
        self._size = 0
        self._data = [None] * capacity
        self.resize_count = 0

    def __len__(self):
        return self._size

    @property
    def capacity(self):
        return self._capacity

    def _check_index(self, index):
        if not 0 <= index < self._size:
            raise IndexError(f"Индекс {index} вне диапазона 0..{self._size - 1}")

    def get(self, index):
        self._check_index(index)
        return self._data[index]

    def set(self, index, value):
        self._check_index(index)
        self._data[index] = value

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_capacity
        self.resize_count += 1

    def append(self, value):
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        self._data[self._size] = value
        self._size += 1

    def insert(self, index, value):
        if not 0 <= index <= self._size:
            raise IndexError(f"Индекс {index} вне диапазона 0..{self._size}")
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        for i in range(self._size, index, -1):
            self._data[i] = self._data[i - 1]
        self._data[index] = value
        self._size += 1

    def remove_at(self, index):
        self._check_index(index)
        value = self._data[index]
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._data[self._size - 1] = None
        self._size -= 1
        return value

    def pop(self):
        if self._size == 0:
            raise IndexError("Массив пуст")
        return self.remove_at(self._size - 1)

    def index_of(self, value):
        for i in range(self._size):
            if self._data[i] == value:
                return i
        return -1

    def clear(self):
        self._data = [None] * self._capacity
        self._size = 0

    def raw(self):
        return list(self._data)

    def __iter__(self):
        for i in range(self._size):
            yield self._data[i]

    def __repr__(self):
        return f"DynamicArray({list(self)}, capacity={self._capacity})"
