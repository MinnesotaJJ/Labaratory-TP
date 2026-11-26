# lab13.py — Вариант 1 (базовый). Список покупок.
# Выбор структуры: list — список небольшой, важен порядок добавления,
# вставка в конец и перебор — O(1) и O(n), чего достаточно для задачи.
# Дополнительная функция: сохранение/загрузка списка в JSON-файл.

import json

class ShoppingList:
    def __init__(self):
        self._items = []

    def add(self, item):
        """Добавление товара (дубликаты разрешены, как в чеке)."""
        self._items.append(item)
        return True

    def remove(self, item):
        """Удаление по названию. Если товара нет — выбрасываем исключение."""
        if item not in self._items:
            raise ValueError(f"Товар '{item}' отсутствует в списке")
        self._items.remove(item)  # удаляет первое вхождение
        return True

    def show(self):
        """Просмотр всех товаров; для пустого списка — пустой список."""
        return list(self._items)

    def save_to_json(self, filename):
        """Дополнительная функция: сохранение списка в JSON."""
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self._items, f, ensure_ascii=False, indent=2)

    def load_from_json(self, filename):
        """Дополнительная функция: загрузка списка из JSON."""
        with open(filename, encoding="utf-8") as f:
            self._items = json.load(f)


def run_tests():
    print("Тест 1. Обычный сценарий: добавление и просмотр")
    s = ShoppingList()
    for x in ["Молоко", "Хлеб", "Яблоки"]:
        s.add(x)
    expected = ["Молоко", "Хлеб", "Яблоки"]
    actual = s.show()
    print("  Ожидалось:", expected, "| Получено:", actual,
          "| Статус:", "PASS" if expected == actual else "FAIL")

    print("Тест 2. Удаление существующего товара")
    s.remove("Хлеб")
    expected = ["Молоко", "Яблоки"]
    actual = s.show()
    print("  Ожидалось:", expected, "| Получено:", actual,
          "| Статус:", "PASS" if expected == actual else "FAIL")

    print("Тест 3. Пустая структура: удаление из пустого списка")
    s2 = ShoppingList()
    try:
        s2.remove("Соль")
        print("  Ожидалось: ValueError | Получено: без ошибки | Статус: FAIL")
    except ValueError as e:
        print("  Ожидалось: ValueError | Получено:", e, "| Статус: PASS")

    print("Тест 4. Отсутствующий элемент: удаление несуществующего товара")
    try:
        s.remove("Кофе")
        print("  Статус: FAIL (ошибки нет)")
    except ValueError as e:
        print("  Получено:", e, "| Статус: PASS")

    print("Тест 5. Граничный случай: дубликаты и повторное удаление")
    s.add("Молоко")   # дубликат
    expected = ["Молоко", "Яблоки", "Молоко"]
    print("  Список с дубликатом:", s.show(),
          "| Статус:", "PASS" if s.show() == expected else "FAIL")
    s.remove("Молоко"); s.remove("Молоко"); s.remove("Яблоки")
    expected = []
    print("  После удаления всех: ожидалось", expected, "| получено", s.show(),
          "| Статус:", "PASS" if s.show() == expected else "FAIL")

    print("Тест 6. Доп. функция: сохранение/загрузка в JSON")
    s3 = ShoppingList()
    s3.add("Чай"); s3.add("Сахар")
    s3.save_to_json("shopping.json")
    s4 = ShoppingList()
    s4.load_from_json("shopping.json")
    print("  После round-trip:", s4.show(),
          "| Статус:", "PASS" if s4.show() == ["Чай", "Сахар"] else "FAIL")


def demo_menu():
    s = ShoppingList()
    while True:
        print("\n1. Добавить  2. Удалить  3. Показать  0. Выход")
        c = input("Выбор: ").strip()
        if c == "1":
            s.add(input("Товар: ").strip())
        elif c == "2":
            try:
                s.remove(input("Товар: ").strip())
            except ValueError as e:
                print("Ошибка:", e)
        elif c == "3":
            print("Список покупок:", s.show())
        elif c == "0":
            break

if __name__ == "__main__":
    run_tests()
