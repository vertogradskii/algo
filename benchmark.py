import time
from collections import deque as py_deque

from structures import CircularQueue, Deque, DynamicArray, LinkedList, Stack


def measure(func, n):
    start = time.perf_counter()
    func(n)
    return (time.perf_counter() - start) * 1000


def bench_dynamic_array(n):
    arr = DynamicArray()
    for i in range(n):
        arr.append(i)
    for _ in range(n):
        arr.pop()


def bench_stack(n):
    st = Stack()
    for i in range(n):
        st.push(i)
    for _ in range(n):
        st.pop()


def bench_queue(n):
    q = CircularQueue(growable=True)
    for i in range(n):
        q.enqueue(i)
    for _ in range(n):
        q.dequeue()


def bench_linked_list(n):
    ll = LinkedList()
    for i in range(n):
        ll.push_back(i)
    for _ in range(n):
        ll.pop_front()


def bench_deque(n):
    d = Deque()
    for i in range(n):
        d.push_back(i)
    for _ in range(n):
        d.pop_front()


def bench_builtin_list_stack(n):
    lst = []
    for i in range(n):
        lst.append(i)
    for _ in range(n):
        lst.pop()


def bench_builtin_list_queue(n):
    lst = []
    for i in range(n):
        lst.append(i)
    for _ in range(n):
        lst.pop(0)


def bench_builtin_deque(n):
    d = py_deque()
    for i in range(n):
        d.append(i)
    for _ in range(n):
        d.popleft()


SCENARIOS = [
    ("DynamicArray: append + pop", bench_dynamic_array),
    ("Stack: push + pop", bench_stack),
    ("CircularQueue: enqueue + dequeue", bench_queue),
    ("LinkedList: push_back + pop_front", bench_linked_list),
    ("Deque: push_back + pop_front", bench_deque),
    ("list: append + pop", bench_builtin_list_stack),
    ("list: append + pop(0)", bench_builtin_list_queue),
    ("collections.deque: append + popleft", bench_builtin_deque),
]

SIZES = [1000, 10000, 100000]


def run_all(sizes=SIZES, repeats=3):
    results = {}
    for name, func in SCENARIOS:
        results[name] = [min(measure(func, n) for _ in range(repeats)) for n in sizes]
    return results


if __name__ == "__main__":
    res = run_all()
    print(f"{'Сценарий':40}" + "".join(f"{n:>12}" for n in SIZES))
    for name, times in res.items():
        print(f"{name:40}" + "".join(f"{t:12.2f}" for t in times))
