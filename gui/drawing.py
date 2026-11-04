CELL_W = 56
CELL_H = 40
FILL = "#dbe9f6"
EMPTY = "#f4f4f4"
OUTLINE = "#2b4a6f"
ACCENT = "#c0392b"
FONT = ("DejaVu Sans", 12)
SMALL = ("DejaVu Sans", 9)


def _pointer(canvas, x, y_top, text):
    canvas.create_text(x, y_top - 28, text=text, fill=ACCENT, font=SMALL)
    canvas.create_line(x, y_top - 20, x, y_top - 2, arrow="last", fill=ACCENT, width=2)


def draw_cells(canvas, cells, filled, pointers=None, title=""):
    canvas.delete("all")
    pointers = pointers or {}
    x0, y0 = 20, 70
    if title:
        canvas.create_text(x0, 20, text=title, anchor="w", font=SMALL)
    per_row = max(1, (int(canvas.winfo_width() or 800) - 40) // CELL_W)
    for i, value in enumerate(cells):
        row, col = divmod(i, per_row)
        x = x0 + col * CELL_W
        y = y0 + row * (CELL_H + 60)
        color = FILL if i in filled else EMPTY
        canvas.create_rectangle(x, y, x + CELL_W, y + CELL_H, fill=color, outline=OUTLINE, width=2)
        if i in filled:
            canvas.create_text(x + CELL_W / 2, y + CELL_H / 2, text=str(value), font=FONT)
        canvas.create_text(x + CELL_W / 2, y + CELL_H + 12, text=str(i), font=SMALL, fill="#555")
        labels = [pointers[k] for k in pointers if k == i]
        if labels:
            _pointer(canvas, x + CELL_W / 2, y, ", ".join(labels))


def draw_vertical_stack(canvas, values, capacity=None):
    canvas.delete("all")
    height = int(canvas.winfo_height() or 320)
    x = 120
    y_bottom = height - 20
    total = max(len(values), capacity or 0)
    for i in range(total):
        y = y_bottom - (i + 1) * CELL_H
        filled = i < len(values)
        canvas.create_rectangle(
            x, y, x + CELL_W * 2, y + CELL_H, fill=FILL if filled else EMPTY, outline=OUTLINE, width=2
        )
        if filled:
            canvas.create_text(x + CELL_W, y + CELL_H / 2, text=str(values[i]), font=FONT)
        canvas.create_text(x - 16, y + CELL_H / 2, text=str(i + 1), font=SMALL, fill="#555")
    if values:
        y_top = y_bottom - len(values) * CELL_H + CELL_H / 2
        canvas.create_line(
            x + CELL_W * 2 + 50, y_top, x + CELL_W * 2 + 4, y_top, arrow="last", fill=ACCENT, width=2
        )
        canvas.create_text(
            x + CELL_W * 2 + 70, y_top, text=f"top = {len(values)}", fill=ACCENT, font=SMALL, anchor="w"
        )
    else:
        canvas.create_text(x + CELL_W, y_bottom - CELL_H / 2, text="стек пуст", font=SMALL)


def draw_linked(canvas, values, doubly=False, first="head", last="tail"):
    canvas.delete("all")
    x0, y0 = 20, 70
    gap = 34
    node_w = CELL_W + 20
    per_row = max(1, (int(canvas.winfo_width() or 800) - 40) // (node_w + gap))
    if not values:
        canvas.create_text(x0, y0, text="список пуст (head = None)", anchor="w", font=SMALL)
        return
    for i, value in enumerate(values):
        row, col = divmod(i, per_row)
        x = x0 + col * (node_w + gap)
        y = y0 + row * (CELL_H + 70)
        canvas.create_rectangle(x, y, x + CELL_W, y + CELL_H, fill=FILL, outline=OUTLINE, width=2)
        canvas.create_rectangle(
            x + CELL_W, y, x + node_w, y + CELL_H, fill="#ffffff", outline=OUTLINE, width=2
        )
        canvas.create_text(x + CELL_W / 2, y + CELL_H / 2, text=str(value), font=FONT)
        is_last = i == len(values) - 1
        if is_last:
            canvas.create_text(x + CELL_W + 10, y + CELL_H / 2, text="∅", font=SMALL)
        elif col < per_row - 1:
            canvas.create_line(
                x + CELL_W + 10,
                y + CELL_H / 2 - (6 if doubly else 0),
                x + node_w + gap,
                y + CELL_H / 2 - (6 if doubly else 0),
                arrow="last",
                width=2,
            )
            if doubly:
                canvas.create_line(
                    x + node_w + gap,
                    y + CELL_H / 2 + 6,
                    x + node_w,
                    y + CELL_H / 2 + 6,
                    arrow="last",
                    width=2,
                    fill="#666",
                )
        if i == 0:
            _pointer(canvas, x + CELL_W / 2, y, first)
        if is_last:
            _pointer(canvas, x + CELL_W / 2 + (20 if i == 0 else 0), y, last)


def draw_bar_chart(canvas, names, values, unit="мс"):
    canvas.delete("all")
    width = int(canvas.winfo_width() or 800)
    left = 280
    top = 30
    bar_h = 22
    vmax = max(values) if values else 1
    canvas.create_text(left, 12, text=f"Время выполнения, {unit}", anchor="w", font=SMALL)
    for i, (name, v) in enumerate(zip(names, values, strict=True)):
        y = top + i * (bar_h + 10)
        canvas.create_text(left - 8, y + bar_h / 2, text=name, anchor="e", font=SMALL)
        w = (width - left - 90) * v / vmax
        color = ACCENT if "pop(0)" in name else "#3b6ea5"
        canvas.create_rectangle(left, y, left + max(w, 1), y + bar_h, fill=color, outline="")
        canvas.create_text(left + max(w, 1) + 6, y + bar_h / 2, text=f"{v:.1f}", anchor="w", font=SMALL)
