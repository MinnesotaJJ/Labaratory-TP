def rectangle_area(length, width):
    """
    Возвращает площадь прямоугольника.

    Контракт:
    - length и width должны быть положительными числами (int или float);
    - bool не считается допустимым числовым типом;
    - при некорректных данных вызывается ValueError.
    """
    if (isinstance(length, bool) or isinstance(width, bool)
            or not isinstance(length, (int, float))
            or not isinstance(width, (int, float))
            or length <= 0 or width <= 0):
        raise ValueError("Стороны прямоугольника должны быть положительными числами")

    return length * width
