import math

from numpy.random import Generator

from domain.interfaces.variation import IVariation


class GaussianVariation(IVariation):
    """Вариация Gaussian из статьи (https://flam3.com/flame_draves.pdf)."""

    def update(
        self,
        x: float,  # noqa: ARG002
        y: float,  # noqa: ARG002
        generator: Generator,
        **kwargs: float,  # noqa: ARG002
    ) -> tuple[float, float]:
        """Применяет вариацию Gaussian к точке.

        Args:
            x (float): координата по оси x
            y (float): координата по оси y
            generator (Generator): генератор рандомных чисел.
            **kwargs (float): дополнительные переменные для применения вариации

        Returns:
            tuple[float, float]: преобразованные координаты

        """
        if not generator:
            raise ValueError
        random_sum: float = 0.0
        for _ in range(4):
            random_sum += generator.random()

        random_value: float = generator.random()

        return (random_sum - 2) * math.cos(2 * math.pi * random_value), (
            random_sum - 2
        ) * math.sin(2 * math.pi * random_value)
