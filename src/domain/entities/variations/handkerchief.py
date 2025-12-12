import math

from numpy.random import Generator

from domain.interfaces.variation import IVariation


class HandkerchiefVariation(IVariation):
    """Вариация Handkerchief из статьи (https://flam3.com/flame_draves.pdf)."""

    def update(
        self,
        x: float,
        y: float,
        generator: Generator,  # noqa: ARG002
        **kwargs: float,  # noqa: ARG002
    ) -> tuple[float, float]:
        """Применяет вариацию Handkerchief к точке.

        Args:
            x (float): координата по оси x
            y (float): координата по оси y
            generator (Generator): генератор рандомных чисел.
            **kwargs (float): дополнительные переменные для применения вариации

        Returns:
            tuple[float, float]: преобразованные координаты

        """
        r: float = self._r(x, y)
        theta: float = self._theta(x, y)

        return r * math.sin(theta + r), r * math.cos(theta - r)
