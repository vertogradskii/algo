<h1 align="center">
  Базовые структуры данных на Python
</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/GUI-tkinter-1d3557?style=for-the-badge" alt="tkinter">
  <img src="https://img.shields.io/badge/зависимости-0-2ea44f?style=for-the-badge" alt="Без зависимостей">
  <img src="https://img.shields.io/badge/тесты-10%2F10-2ea44f?style=for-the-badge" alt="Тесты">
  <img src="https://img.shields.io/badge/license-GPL--3.0-blue?style=for-the-badge" alt="GPL-3.0">
</p>

<p align="center">
  <b>Пять классических структур данных, написанных с нуля, и приложение,<br>в котором видно, что происходит у них внутри при каждой операции.</b>
</p>

<p align="center">
  <a href="#-возможности">Возможности</a> •
  <a href="#-галерея">Галерея</a> •
  <a href="#-сложность-операций">Сложность</a> •
  <a href="#-производительность">Производительность</a> •
  <a href="#-быстрый-старт">Быстрый старт</a> •
  <a href="#-архитектура">Архитектура</a>
</p>

<br>

<p align="center">
  <img src="docs/screenshots/demo.gif" alt="Демонстрация: очередь на кольцевом буфере, связный список и стек" width="88%">
</p>

<p align="center"><sub>Очередь переходит через границу кольцевого буфера, список разворачивается на месте, стек растёт и уменьшается</sub></p>

<br>

## ✨ Возможности

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>🧱 Всё с нуля</h4>
      Массив, список, стек, очередь и дек реализованы вручную. Встроенные <code>list.append</code> и <code>collections.deque</code> не используются как готовые решения.
    </td>
    <td width="50%" valign="top">
      <h4>👀 Наглядная отрисовка</h4>
      Видны свободная ёмкость массива, переход через границу кольцевого буфера, ссылки между узлами и указатели <code>head</code>, <code>tail</code> и <code>top</code>.
    </td>
  </tr>
  <tr>
    <td valign="top">
      <h4>📜 Журнал операций</h4>
      Каждый вызов записывается с аргументами и результатом: <code>insert(1, 15)</code>, <code>dequeue() → 4</code>.
    </td>
    <td valign="top">
      <h4>🛡️ Понятные ошибки</h4>
      При выходе индекса за границы, переполнении и извлечении из пустой структуры показывается сообщение, и приложение продолжает работать.
    </td>
  </tr>
  <tr>
    <td valign="top">
      <h4>⏱️ Встроенный бенчмарк</h4>
      Сравнение собственных реализаций со встроенными <code>list</code> и <code>collections.deque</code>: таблица и диаграмма прямо в приложении.
    </td>
    <td valign="top">
      <h4>📦 Ноль зависимостей</h4>
      Нужна только стандартная библиотека Python. Клонируете репозиторий и запускаете.
    </td>
  </tr>
</table>

## 🖼 Галерея

<table>
  <tr>
    <td align="center"><img src="docs/screenshots/array.png" alt="Динамический массив"><br><b>Динамический массив</b><br><sub>удвоение ёмкости 1 → 2 → 4 → 8</sub></td>
    <td align="center"><img src="docs/screenshots/linked-list.png" alt="Связный список"><br><b>Односвязный список</b><br><sub>узлы, ссылки, указатели head и tail</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/screenshots/stack.png" alt="Стек"><br><b>Стек</b><br><sub>LIFO, указатель вершины</sub></td>
    <td align="center"><img src="docs/screenshots/queue.png" alt="Очередь"><br><b>Очередь на кольцевом буфере</b><br><sub>tail = (head + size) mod capacity</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/screenshots/deque.png" alt="Дек"><br><b>Дек</b><br><sub>двусвязный список, оба конца за O(1)</sub></td>
    <td align="center"><img src="docs/screenshots/error.png" alt="Ошибка"><br><b>Обработка ошибок</b><br><sub>сообщение вместо падения</sub></td>
  </tr>
</table>

## 📊 Сложность операций

| Структура | Класс | Устройство | Ключевые операции | Сложность |
| :-- | :-- | :-- | :-- | :-- |
| Динамический массив | `DynamicArray` | блок памяти с удвоением | `append` `insert` `get` `set` `remove_at` `pop` `index_of` | доступ **O(1)**, `append` **O(1)\***, вставка O(n) |
| Односвязный список | `LinkedList` | узлы `Node`, `head` и `tail` | `push_front` `push_back` `insert` `pop_front` `remove` `find` `reverse` | концы **O(1)**, поиск O(n) |
| Стек | `Stack` | поверх `DynamicArray` | `push` `pop` `peek` | **O(1)\*** |
| Очередь | `CircularQueue` | кольцевой буфер | `enqueue` `dequeue` `front` | **O(1)** |
| Дек | `Deque` | двусвязный список `DNode` | `push_front` `push_back` `pop_front` `pop_back` | **O(1)** |

<sub>\* Амортизированно: при удвоении ёмкости n добавлений стоят меньше 3n элементарных операций.</sub>

## ⚡ Производительность

<p align="center">
  <img src="docs/screenshots/benchmark-chart.png" alt="График времени выполнения" width="85%">
</p>

Время всех собственных реализаций растёт линейно, как и предсказывает теория. Очередь на `list.pop(0)` растёт квадратично: при n = 100 000 кольцевой буфер обгоняет её **примерно в 11 раз**. Встроенные контейнеры написаны на C и поэтому быстрее в абсолютных числах, но порядок роста у них тот же.

<details>
<summary><b>Таблица замеров</b> (мс, лучшее из трёх запусков)</summary>
<br>

| Сценарий | n = 1 000 | n = 10 000 | n = 100 000 |
| :-- | --: | --: | --: |
| `DynamicArray` append + pop | 0.46 | 5.37 | 57.29 |
| `Stack` push + pop | 0.70 | 8.23 | 82.05 |
| `CircularQueue` enqueue + dequeue | 0.50 | 5.55 | 66.62 |
| `LinkedList` push_back + pop_front | 0.34 | 4.05 | 50.81 |
| `Deque` push_back + pop_front | 0.36 | 4.50 | 57.02 |
| `list` append + pop | 0.06 | 0.65 | 8.70 |
| `list` append + **pop(0)** | 0.12 | 7.19 | **725.79** |
| `collections.deque` append + popleft | 0.06 | 0.67 | 8.24 |

<p align="center"><img src="docs/screenshots/benchmark.png" alt="Вкладка сравнения" width="80%"></p>
</details>

## 🚀 Быстрый старт

```bash
git clone https://github.com/maybe-Inhuman/algo.git
cd algo
python main.py
```

> [!NOTE]
> Нужен Python 3.10 или новее. В Linux tkinter иногда ставится отдельно: `sudo apt install python3-tk`.

```bash
python -m unittest -v   # автотесты
python benchmark.py     # замеры в консоли
```

Структуры не зависят от интерфейса и подключаются как обычный пакет:

```python
from structures import CircularQueue, LinkedList

q = CircularQueue(capacity=3)
for x in (1, 2, 3):
    q.enqueue(x)
q.dequeue()      # 1
q.enqueue(4)     # попадает в ячейку 0 буфера
list(q)          # [2, 3, 4]

ll = LinkedList()
for x in (1, 2, 3):
    ll.push_back(x)
ll.reverse()
list(ll)         # [3, 2, 1]
```

## 🏗 Архитектура

```mermaid
flowchart TD
    main["main.py"] --> app["gui/app.py<br/>главное окно и вкладки"]
    app --> tabs["вкладки структур"]
    app --> bench_tab["вкладка «Сравнение»"]
    tabs --> drawing["gui/drawing.py<br/>отрисовка на Canvas"]
    bench_tab --> drawing
    bench_tab --> bench["benchmark.py"]
    tabs --> core
    bench --> core
    tests["tests/"] -.-> core
    subgraph core ["structures/"]
        da["DynamicArray"]
        ll["LinkedList"]
        st["Stack"]
        cq["CircularQueue"]
        dq["Deque"]
        st --> da
    end
```

```
algo/
├── main.py                 точка входа
├── benchmark.py            сценарии и замеры времени
├── structures/             ядро: реализации структур данных
│   ├── dynamic_array.py
│   ├── linked_list.py
│   ├── stack.py
│   ├── queue.py
│   └── deque.py
├── gui/
│   ├── app.py              окно, меню, вкладки
│   └── drawing.py          отрисовка структур
├── tests/
│   └── test_structures.py  10 автотестов
└── docs/screenshots/       изображения для README
```

## 🧪 Тестирование

Десять тестов `unittest` проверяют операции всех структур и граничные случаи: извлечение из пустой структуры, переполнение, переход через границу кольцевого буфера, расширение массива с 1 до 16 ячеек и разворот списка. Упражнения 10.1-1 и 10.1-3 из учебника Т. Кормена «Алгоритмы: построение и анализ» тоже оформлены как тесты, и программа даёт тот же результат, что и ручной расчёт.

<br>

