import tkinter as tk
from tkinter import messagebox, ttk

import benchmark
from gui import drawing
from structures import CircularQueue, Deque, DynamicArray, LinkedList, Stack

APP_TITLE = "Базовые структуры данных"


def parse_value(text):
    text = text.strip()
    if not text:
        raise ValueError("Введите значение")
    try:
        return int(text)
    except ValueError:
        try:
            return float(text)
        except ValueError:
            return text


def parse_index(text):
    try:
        return int(text.strip())
    except ValueError:
        raise ValueError("Индекс должен быть целым числом") from None


class StructureTab(ttk.Frame):
    title = ""
    description = ""

    def __init__(self, master):
        super().__init__(master, padding=8)
        ttk.Label(self, text=self.description, wraplength=900, justify="left").pack(anchor="w")

        controls = ttk.Frame(self)
        controls.pack(fill="x", pady=6)
        ttk.Label(controls, text="Значение:").grid(row=0, column=0, sticky="w")
        self.value_var = tk.StringVar()
        self.value_entry = ttk.Entry(controls, textvariable=self.value_var, width=10)
        self.value_entry.grid(row=0, column=1, padx=4)
        self.index_var = tk.StringVar(value="0")
        self.extra_controls(controls)
        self.buttons = ttk.Frame(controls)
        self.buttons.grid(row=1, column=0, columnspan=8, sticky="w", pady=(6, 0))
        self.make_buttons()

        self.status = tk.StringVar()
        ttk.Label(self, textvariable=self.status, font=("DejaVu Sans", 10, "bold")).pack(
            side="bottom", anchor="w", pady=(6, 0)
        )

        body = ttk.Frame(self)
        body.pack(fill="both", expand=True)
        self.canvas = tk.Canvas(
            body, bg="white", height=300, highlightthickness=1, highlightbackground="#aaa"
        )
        self.canvas.pack(side="left", fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda e: self.redraw())

        log_frame = ttk.LabelFrame(body, text="Журнал операций", padding=4)
        log_frame.pack(side="right", fill="y", padx=(8, 0))
        self.log = tk.Listbox(log_frame, width=34, height=14, font=("DejaVu Sans Mono", 9))
        self.log.pack(fill="both", expand=True)

        self.reset()

    def extra_controls(self, frame):
        pass

    def make_buttons(self):
        pass

    def reset(self):
        pass

    def redraw(self):
        pass

    def state_text(self):
        return ""

    def add_button(self, text, command, args=""):
        ttk.Button(self.buttons, text=text, command=lambda: self.run(text, command, args)).pack(
            side="left", padx=2
        )

    def call_label(self, name, args):
        parts = []
        if "i" in args:
            parts.append(self.index_var.get().strip())
        if "v" in args:
            parts.append(self.value_var.get().strip())
        return f"{name}({', '.join(parts)})"

    def run(self, name, command, args=""):
        label = self.call_label(name, args)
        try:
            result = command()
        except (ValueError, IndexError, OverflowError) as err:
            self.write_log(f"{label}: ошибка")
            messagebox.showerror("Ошибка операции", str(err), parent=self)
            return
        msg = label if result is None else f"{label} → {result}"
        self.write_log(msg)
        self.redraw()
        self.status.set(self.state_text())

    def write_log(self, text):
        self.log.insert("end", f"{self.log.size() + 1:>2}. {text}")
        self.log.see("end")

    def value(self):
        return parse_value(self.value_var.get())

    def index(self):
        return parse_index(self.index_var.get())

    def recreate(self):
        self.log.delete(0, "end")
        self.reset()
        self.write_log("Структура создана заново")
        self.redraw()
        self.status.set(self.state_text())


class ArrayTab(StructureTab):
    title = "Динамический массив"
    description = (
        "Динамический массив хранит элементы в непрерывном блоке. "
        "При заполнении блок удваивается, поэтому добавление в конец в среднем стоит O(1)."
    )

    def extra_controls(self, frame):
        ttk.Label(frame, text="Индекс:").grid(row=0, column=2, padx=(12, 0))
        ttk.Entry(frame, textvariable=self.index_var, width=6).grid(row=0, column=3, padx=4)

    def make_buttons(self):
        self.add_button("append", lambda: self.arr.append(self.value()), "v")
        self.add_button("insert", lambda: self.arr.insert(self.index(), self.value()), "iv")
        self.add_button("get", lambda: self.arr.get(self.index()), "i")
        self.add_button("set", lambda: self.arr.set(self.index(), self.value()), "iv")
        self.add_button("remove_at", lambda: self.arr.remove_at(self.index()), "i")
        self.add_button("pop", lambda: self.arr.pop())
        self.add_button("index_of", lambda: self.arr.index_of(self.value()), "v")
        ttk.Button(self.buttons, text="Очистить", command=self.recreate).pack(side="left", padx=(12, 2))

    def reset(self):
        self.arr = DynamicArray(capacity=1)

    def redraw(self):
        drawing.draw_cells(
            self.canvas,
            self.arr.raw(),
            set(range(len(self.arr))),
            title="Внутренний блок памяти (серые ячейки — свободная ёмкость)",
        )

    def state_text(self):
        return f"Размер: {len(self.arr)}   Ёмкость: {self.arr.capacity}   Расширений: {self.arr.resize_count}"


class ListTab(StructureTab):
    title = "Связный список"
    description = (
        "Односвязный список состоит из узлов «значение + ссылка на следующий». "
        "Вставка в начало и в конец — O(1), поиск и доступ по индексу — O(n)."
    )

    def extra_controls(self, frame):
        ttk.Label(frame, text="Индекс:").grid(row=0, column=2, padx=(12, 0))
        ttk.Entry(frame, textvariable=self.index_var, width=6).grid(row=0, column=3, padx=4)

    def make_buttons(self):
        self.add_button("push_front", lambda: self.ll.push_front(self.value()), "v")
        self.add_button("push_back", lambda: self.ll.push_back(self.value()), "v")
        self.add_button("insert", lambda: self.ll.insert(self.index(), self.value()), "iv")
        self.add_button("pop_front", lambda: self.ll.pop_front())
        self.add_button("remove", lambda: self.ll.remove(self.value()), "v")
        self.add_button("find", lambda: self.ll.find(self.value()), "v")
        self.add_button("reverse", lambda: self.ll.reverse())
        ttk.Button(self.buttons, text="Очистить", command=self.recreate).pack(side="left", padx=(12, 2))

    def reset(self):
        self.ll = LinkedList()

    def redraw(self):
        drawing.draw_linked(self.canvas, list(self.ll))

    def state_text(self):
        head = self.ll.head.value if self.ll.head else None
        tail = self.ll.tail.value if self.ll.tail else None
        return f"Длина: {len(self.ll)}   head: {head}   tail: {tail}"


class StackTab(StructureTab):
    title = "Стек"
    description = (
        "Стек работает по принципу LIFO: последним пришёл — первым ушёл. "
        "Элементы добавляются и снимаются только с вершины, все операции — O(1)."
    )

    def extra_controls(self, frame):
        ttk.Label(frame, text="Ёмкость:").grid(row=0, column=2, padx=(12, 0))
        self.cap_var = tk.StringVar(value="6")
        ttk.Spinbox(frame, from_=1, to=12, textvariable=self.cap_var, width=4).grid(row=0, column=3, padx=4)
        ttk.Button(frame, text="Создать", command=self.recreate).grid(row=0, column=4, padx=4)

    def make_buttons(self):
        self.add_button("push", lambda: self.st.push(self.value()), "v")
        self.add_button("pop", lambda: self.st.pop())
        self.add_button("peek", lambda: self.st.peek())
        self.add_button("is_empty", lambda: self.st.is_empty())
        self.add_button("size", lambda: self.st.size())

    def reset(self):
        self.capacity = max(1, min(12, int(self.cap_var.get() or 6)))
        self.st = Stack(capacity=self.capacity, fixed=True)

    def redraw(self):
        drawing.draw_vertical_stack(self.canvas, list(self.st), self.capacity)

    def state_text(self):
        top = self.st.peek() if not self.st.is_empty() else None
        return (
            f"Элементов: {self.st.size()} из {self.capacity}   Вершина: {top}   Содержимое: {list(self.st)}"
        )


class QueueTab(StructureTab):
    title = "Очередь"
    description = (
        "Очередь работает по принципу FIFO: первым пришёл — первым ушёл. "
        "Кольцевой буфер: индекс конца tail = (head + size) mod capacity, все операции — O(1)."
    )

    def extra_controls(self, frame):
        ttk.Label(frame, text="Ёмкость:").grid(row=0, column=2, padx=(12, 0))
        self.cap_var = tk.StringVar(value="6")
        ttk.Spinbox(frame, from_=1, to=12, textvariable=self.cap_var, width=4).grid(row=0, column=3, padx=4)
        ttk.Button(frame, text="Создать", command=self.recreate).grid(row=0, column=4, padx=4)

    def make_buttons(self):
        self.add_button("enqueue", lambda: self.q.enqueue(self.value()), "v")
        self.add_button("dequeue", lambda: self.q.dequeue())
        self.add_button("front", lambda: self.q.front())
        self.add_button("is_empty", lambda: self.q.is_empty())
        self.add_button("size", lambda: self.q.size())

    def reset(self):
        cap = max(1, min(12, int(self.cap_var.get() or 6)))
        self.q = CircularQueue(capacity=cap)

    def redraw(self):
        raw = self.q.raw()
        filled = {(self.q.head + i) % self.q.capacity for i in range(len(self.q))}
        pointers = {self.q.head: "head"}
        if self.q.tail == self.q.head:
            pointers = {self.q.head: "head = tail" + (" (заполнена)" if self.q.is_full() else "")}
        else:
            pointers[self.q.tail] = "tail"
        drawing.draw_cells(
            self.canvas, raw, filled, pointers, title="Кольцевой буфер (после последней ячейки идёт ячейка 0)"
        )

    def state_text(self):
        return (
            f"Элементов: {len(self.q)} из {self.q.capacity}   head = {self.q.head}   "
            f"tail = {self.q.tail}   Очередь: {list(self.q)}"
        )


class DequeTab(StructureTab):
    title = "Дек"
    description = (
        "Дек — двусторонняя очередь на двусвязном списке: каждый узел знает "
        "предыдущий и следующий. Добавление и удаление с обоих концов — O(1)."
    )

    def make_buttons(self):
        self.add_button("push_front", lambda: self.d.push_front(self.value()), "v")
        self.add_button("push_back", lambda: self.d.push_back(self.value()), "v")
        self.add_button("pop_front", lambda: self.d.pop_front())
        self.add_button("pop_back", lambda: self.d.pop_back())
        self.add_button("peek_front", lambda: self.d.peek_front())
        self.add_button("peek_back", lambda: self.d.peek_back())
        ttk.Button(self.buttons, text="Очистить", command=self.recreate).pack(side="left", padx=(12, 2))

    def reset(self):
        self.d = Deque()

    def redraw(self):
        drawing.draw_linked(self.canvas, list(self.d), doubly=True, first="front", last="back")

    def state_text(self):
        return f"Элементов: {len(self.d)}   Содержимое: {list(self.d)}"


class BenchmarkTab(ttk.Frame):
    title = "Сравнение"

    def __init__(self, master):
        super().__init__(master, padding=8)
        ttk.Label(
            self,
            wraplength=900,
            justify="left",
            text=(
                "Замер времени n добавлений и n извлечений для каждой структуры "
                "(минимум из трёх запусков). "
                "Для сравнения приведены встроенные list и collections.deque."
            ),
        ).pack(anchor="w")
        top = ttk.Frame(self)
        top.pack(fill="x", pady=6)
        self.run_btn = ttk.Button(top, text="Запустить замеры", command=self.start)
        self.run_btn.pack(side="left")
        self.status = tk.StringVar(value="Нажмите «Запустить замеры»")
        ttk.Label(top, textvariable=self.status).pack(side="left", padx=10)

        cols = ["name"] + [str(n) for n in benchmark.SIZES]
        self.table = ttk.Treeview(self, columns=cols, show="headings", height=8)
        self.table.heading("name", text="Сценарий")
        self.table.column("name", width=320)
        for n in benchmark.SIZES:
            self.table.heading(str(n), text=f"n = {n}, мс")
            self.table.column(str(n), width=130, anchor="e")
        self.table.pack(fill="x")
        ttk.Label(self, text=f"Диаграмма для n = {benchmark.SIZES[-1]}:").pack(anchor="w", pady=(8, 0))
        self.canvas = tk.Canvas(
            self, bg="white", height=300, highlightthickness=1, highlightbackground="#aaa"
        )
        self.canvas.pack(fill="both", expand=True)

    def start(self):
        self.run_btn.state(["disabled"])
        self.status.set("Идут замеры, подождите…")
        self.after(50, self.measure)

    def measure(self):
        results = benchmark.run_all()
        self.table.delete(*self.table.get_children())
        for name, times in results.items():
            self.table.insert("", "end", values=[name] + [f"{t:.2f}" for t in times])
        drawing.draw_bar_chart(self.canvas, list(results), [t[-1] for t in results.values()])
        self.status.set("Замеры завершены")
        self.run_btn.state(["!disabled"])


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("1180x720")
        self.minsize(900, 560)
        style = ttk.Style(self)
        if "clam" in style.theme_names():
            style.theme_use("clam")
        self.option_add("*Font", ("DejaVu Sans", 10))

        menu = tk.Menu(self)
        file_menu = tk.Menu(menu, tearoff=False)
        file_menu.add_command(label="Выход", command=self.destroy)
        menu.add_cascade(label="Файл", menu=file_menu)
        help_menu = tk.Menu(menu, tearoff=False)
        help_menu.add_command(label="О программе", command=self.show_about)
        menu.add_cascade(label="Справка", menu=help_menu)
        self.config(menu=menu)

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=6, pady=6)
        self.tabs = {}
        for cls in (ArrayTab, ListTab, StackTab, QueueTab, DequeTab, BenchmarkTab):
            tab = cls(self.notebook)
            self.notebook.add(tab, text=cls.title)
            self.tabs[cls.title] = tab

    def show_about(self):
        messagebox.showinfo(
            "О программе",
            (
                "Базовые структуры данных, версия 1.0\n\n"
                "Демонстрация динамического массива, односвязного списка, стека, "
                "очереди на кольцевом буфере и дека на двусвязном списке.\n\n"
                "Курсовой проект по дисциплине «Алгоритмизация и программирование».\n"
                "Автор: Вертоградский Ф.В., группа ДЭ 15-25, 2026 г."
            ),
            parent=self,
        )
