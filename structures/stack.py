from .dynamic_array import DynamicArray


class Stack:
    def __init__(self, capacity=4, fixed=False):
        self._items = DynamicArray(capacity)
        self._limit = capacity if fixed else None

    def __len__(self):
        return len(self._items)

    def size(self):
        return len(self._items)

    def is_empty(self):
        return len(self._items) == 0

    def is_full(self):
        return self._limit is not None and len(self._items) >= self._limit

    def push(self, value):
        if self.is_full():
            raise OverflowError("Стек переполнен")
        self._items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("Стек пуст: извлечение невозможно")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Стек пуст")
        return self._items.get(len(self._items) - 1)

    def clear(self):
        self._items.clear()

    def __iter__(self):
        return iter(self._items)

    def __repr__(self):
        return f"Stack({list(self)})"
