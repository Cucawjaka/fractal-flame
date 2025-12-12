from numpy.random import Generator

from domain.interfaces.variation import EPS, IVariation


class Spherical(IVariation):
    """Вариация Spherical из статьи (https://flam3.com/flame_draves.pdf)."""

    def update(
        self,
        x: float,
        y: float,
        generator: Generator,  # noqa: ARG002
        **kwargs: float,  # noqa: ARG002
    ) -> tuple[float, float]:
        """Применяет вариацию к точке.

        Args:
            x (float): координата по оси x
            y (float): координата по оси y
            generator (Generator): генератор рандомных чисел.
            **kwargs (float): дополнительные переменные для применения вариации

        Returns:
            tuple[float, float]: преобразованные координаты

        """
        r: float = max(self._r(x, y), EPS)
        k: float = 1 / (r**2)
        return k * x, k * y
