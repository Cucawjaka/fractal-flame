from dataclasses import dataclass


@dataclass(frozen=True)
class Affine:
    """Класс для представления параметров афинного преобразования."""

    a: float
    b: float
    c: float
    d: float
    e: float
    f: float
    color: float

    def apply(self, x: float, y: float) -> tuple[float, float]:
        """Применяет аффинное преобразование к точке x,y.

        Args:
            x (float): координата точки по оси x
            y (float): координата точки по оси y

        Returns:
            tuple[float, float]: новая точка

        """
        new_x: float = x * self.a + y * self.b + self.c
        new_y: float = x * self.d + y * self.e + self.f

        return new_x, new_y
