import math

from numpy.random import Generator

from domain.interfaces.variation import IVariation

EPS = 0.5


class JuliaVariation(IVariation):
    """Вариация Julia из статьи (https://flam3.com/flame_draves.pdf)."""

    def update(
        self,
        x: float,
        y: float,
        generator: Generator,
        **kwargs: float,  # noqa: ARG002
    ) -> tuple[float, float]:
        """Применяет вариацию Julia к точке.

        Args:
            x (float): координата по оси x
            y (float): координата по оси y
            generator (Generator): генератор рандомных чисел.
            **kwargs (float): дополнительные переменные для применения вариации

        Returns:
            tuple[float, float]: преобразованные координаты

        """
        r_root: float = self._r(x, y) ** 0.5
        angle: float = self._theta(x, y)
        if generator and generator.random() < EPS:
            angle += math.pi

        return r_root * math.cos(angle), r_root * math.sin(angle)
