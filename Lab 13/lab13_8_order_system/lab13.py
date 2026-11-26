# lab13.py — Вариант 8 (средний). Система заказов.
# Выбор структуры: collections.deque — очередь FIFO, заявки обрабатываются
# строго в порядке поступления; добавление в конец и извлечение слева — O(1).
# Поиск по номеру — линейный O(n), приемлем для малой очереди.
# Дополнительная функция: статистика по категориям товаров в очереди.

from collections import deque
from collections import Counter

class OrderSystem:
    def __init__(self):
        self._queue = deque()   # элементы: {"id", "item", "qty"}
        self._next_id = 1

    def add_order(self, item, qty):
        """Приём заказа; номер присваивается автоматически."""
        if qty <= 0:
            raise ValueError("Количество должно быть положительным")
        order = {"id": self._next_id, "item": item, "qty": qty}
        self._queue.append(order)
        self._next_id += 1
        return order["id"]

    def serve_first(self):
        """Выдача первого заказа в очереди (FIFO)."""
        if not self._queue:
            raise IndexError("Очередь заказов пуста")
        return self._queue.popleft()

    def find_by_id(self, order_id):
        """Поиск заказа по номеру; None, если не найден."""
        for o in self._queue:
            if o["id"] == order_id:
                return o
        return None

    def remaining_report(self):
        """Отчёт об оставшихся заказах."""
        return list(self._queue)

    def stats(self):
        """Дополнительная функция: сколько заказов по каждому товару."""
        return dict(Counter(o["item"] for o in self._queue))


def run_tests():
    print("Тест 1. Обычный сценарий: приём и выдача по FIFO")
    os_ = OrderSystem()
    id1 = os_.add_order("Книга", 1)
    id2 = os_.add_order("Кружка", 2)
    served = os_.serve_first()
    expected = 1
    print("  Ожидалось: заказ №1 | Получено: №", served["id"],
          "| Статус:", "PASS" if served["id"] == expected else "FAIL")

    print("Тест 2. Пустая очередь: выдача из пустой")
    os2 = OrderSystem()
    try:
        os2.serve_first()
        print("  Статус: FAIL (ошибки нет)")
    except IndexError as e:
        print("  Получено:", e, "| Статус: PASS")

    print("Тест 3. Поиск по номеру: найден / не найден")
    found = os_.find_by_id(id2)
    print("  Заказ №", id2, "найден:", found,
          "| Статус:", "PASS" if found and found["item"] == "Кружка" else "FAIL")
    missing = os_.find_by_id(999)
    print("  Заказ №999:", missing, "| Статус:",
          "PASS" if missing is None else "FAIL")

    print("Тест 4. Граничный случай: нулевое количество")
    try:
        os_.add_order("Ручка", 0)
        print("  Статус: FAIL")
    except ValueError as e:
        print("  Получено:", e, "| Статус: PASS")

    print("Тест 5. Дубликаты: несколько одинаковых заказов")
    for _ in range(3):
        os_.add_order("Блокнот", 1)
    rep = os_.remaining_report()
    print("  Оставшихся заказов: ожидалось 4 | получено", len(rep),
          "| Статус:", "PASS" if len(rep) == 4 else "FAIL")

    print("Тест 6. Доп. функция: статистика по товарам")
    st = os_.stats()
    print("  Ожидалось: {'Кружка': 1, 'Блокнот': 3} | Получено:", st,
          "| Статус:", "PASS" if st == {"Кружка": 1, "Блокнот": 3} else "FAIL")


def demo_menu():
    os_ = OrderSystem()
    while True:
        print("\n1. Принять заказ  2. Выдать первый  3. Найти по номеру  4. Очередь  5. Статистика  0. Выход")
        c = input("Выбор: ").strip()
        if c == "1":
            try:
                oid = os_.add_order(input("Товар: ").strip(),
                                    int(input("Кол-во: ")))
                print("Принят заказ №", oid)
            except ValueError as e:
                print("Ошибка:", e)
        elif c == "2":
            try:
                print("Выдан:", os_.serve_first())
            except IndexError as e:
                print("Ошибка:", e)
        elif c == "3":
            print(os_.find_by_id(int(input("Номер: "))))
        elif c == "4":
            print("Очередь:", os_.remaining_report())
        elif c == "5":
            print("Статистика:", os_.stats())
        elif c == "0":
            break

if __name__ == "__main__":
    run_tests()
