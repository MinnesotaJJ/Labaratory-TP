import unittest
from solution import rectangle_area


class RectangleAreaTests(unittest.TestCase):
    # Обычный случай
    def test_regular_rectangle(self):
        self.assertEqual(rectangle_area(5, 4), 20)

    # Граничный случай: небольшие положительные стороны
    def test_small_positive_sides(self):
        self.assertAlmostEqual(rectangle_area(0.1, 0.2), 0.02)

    # Граничный случай: обе стороны равны единице
    def test_unit_square(self):
        self.assertEqual(rectangle_area(1, 1), 1)

    # Некорректный ввод: нулевая сторона
    def test_zero_side_raises_value_error(self):
        with self.assertRaises(ValueError):
            rectangle_area(0, 5)

    # Некорректный ввод: отрицательная сторона
    def test_negative_side_raises_value_error(self):
        with self.assertRaises(ValueError):
            rectangle_area(5, -3)

    # Творческое задание: запрещаем строки и другие нечисловые значения
    def test_non_numeric_side_raises_value_error(self):
        with self.assertRaises(ValueError):
            rectangle_area("5", 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
