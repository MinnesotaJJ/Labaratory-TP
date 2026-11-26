# lab13.py — Вариант 19 (повышенный). Граф маршрутов.
# Выбор структур:
#  - dict (словарь смежности) — вершины уникальны, нужен O(1) доступ к соседям;
#  - deque — очередь для BFS: извлечение слева O(1), что даёт суммарно O(V+E).
# Дополнительная функция: экспорт графа в JSON.

from collections import deque
import json

class RouteGraph:
    def __init__(self):
        self._graph = {}

    def add_vertex(self, v):
        if v not in self._graph:
            self._graph[v] = []

    def add_edge(self, a, b):
        """Неориентированное ребро; вершины создаются при необходимости."""
        self.add_vertex(a)
        self.add_vertex(b)
        if b not in self._graph[a]:
            self._graph[a].append(b)
        if a not in self._graph[b]:
            self._graph[b].append(a)

    def neighbors(self, v):
        return list(self._graph.get(v, []))

    def bfs_shortest_path(self, start, goal):
        """Кратчайший путь в невзвешенном графе (BFS). None, если пути нет."""
        if start not in self._graph or goal not in self._graph:
            return None
        visited = {start}
        prev = {start: None}
        q = deque([start])
        while q:
            v = q.popleft()
            if v == goal:
                # восстановление пути
                path = []
                while v is not None:
                    path.append(v)
                    v = prev[v]
                return path[::-1]
            for w in self._graph[v]:
                if w not in visited:
                    visited.add(w)
                    prev[w] = v
                    q.append(w)
        return None

    def export_json(self, filename):
        """Дополнительная функция: экспорт графа в JSON."""
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self._graph, f, ensure_ascii=False, indent=2)


def run_tests():
    def build():
        g = RouteGraph()
        for a, b in [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("D", "E")]:
            g.add_edge(a, b)
        return g

    print("Тест 1. Обычный сценарий: кратчайший путь A->E")
    g = build()
    expected = ["A", "B", "D", "E"]   # 3 рёбра, как и A-C-D-E
    actual = g.bfs_shortest_path("A", "E")
    print("  Получено:", actual, "| длина", len(actual) - 1, "рёбер | Статус:",
          "PASS" if actual is not None and len(actual) - 1 == 3 else "FAIL")

    print("Тест 2. Пустой граф / отсутствующая вершина")
    g2 = RouteGraph()
    print("  Пустой граф A->E:", g2.bfs_shortest_path("A", "E"),
          "| Статус:", "PASS" if g2.bfs_shortest_path("A", "E") is None else "FAIL")
    print("  В графе без B:", g.bfs_shortest_path("A", "Z"),
          "| Статус:", "PASS" if g.bfs_shortest_path("A", "Z") is None else "FAIL")

    print("Тест 3. Путь в саму себя")
    actual = g.bfs_shortest_path("A", "A")
    print("  Ожидалось: ['A'] | Получено:", actual,
          "| Статус:", "PASS" if actual == ["A"] else "FAIL")

    print("Тест 4. Граничный случай: изолированная вершина")
    g3 = build()
    g3.add_vertex("X")  # ни с кем не связана
    actual = g3.bfs_shortest_path("A", "X")
    print("  Ожидалось: None | Получено:", actual,
          "| Статус:", "PASS" if actual is None else "FAIL")

    print("Тест 5. Повтор/дубликат ребра не портит граф")
    g.add_edge("A", "B")
    g.add_edge("A", "B")
    print("  Соседи A:", sorted(g.neighbors("A")),
          "| Статус:", "PASS" if sorted(g.neighbors("A")) == ["B", "C"] else "FAIL")

    print("Тест 6. Доп. функция: экспорт в JSON")
    g.export_json("graph.json")
    with open("graph.json", encoding="utf-8") as f:
        loaded = json.load(f)
    print("  Ключи в JSON:", sorted(loaded),
          "| Статус:", "PASS" if sorted(loaded) == ["A", "B", "C", "D", "E"] else "FAIL")


def demo_menu():
    g = RouteGraph()
    while True:
        print("\n1. Добавить маршрут  2. Кратчайший путь  3. Соседи  4. Экспорт  0. Выход")
        c = input("Выбор: ").strip()
        if c == "1":
            a = input("От: ").strip(); b = input("До: ").strip()
            g.add_edge(a, b)
        elif c == "2":
            a = input("От: ").strip(); b = input("До: ").strip()
            print("Путь:", g.bfs_shortest_path(a, b))
        elif c == "3":
            print("Соседи:", g.neighbors(input("Вершина: ").strip()))
        elif c == "4":
            g.export_json("graph.json")
            print("Экспортировано в graph.json")
        elif c == "0":
            break

if __name__ == "__main__":
    run_tests()
