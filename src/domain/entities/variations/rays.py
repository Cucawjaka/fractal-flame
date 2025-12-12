import math

from numpy.random import Generator

from domain.interfaces.variation import EPS, IVariation


class RaysVariation(IVariation):
    """Вариация Rays из статьи (https://flam3.com/flame_draves.pdf)."""

    def __init__(self, **kwargs: float) -> None:
        super().__init__()
        random_value: float | None = kwargs.get("random_value")
        if random_value:
            self._random_value: float = random_value
        else:
            raise ValueError

    def update(
        self,
        x: float,
        y: float,
        generator: Generator,
        **kwargs: float,  # noqa: ARG002
    ) -> tuple[float, float]:
        """Применяет вариацию Rays к точке.

        Args:
            x (float): координата по оси x
            y (float): координата по оси y
            generator (Generator): генератор рандомных чисел.
            **kwargs (float): дополнительные переменные для применения вариации

        Returns:
            tuple[float, float]: преобразованные координаты

        """
        r: float = max(self._r(x, y), EPS)

        k: float = (
            self._random_value
            * math.tan(math.pi * self._random_value * generator.random())
            / r**2
        )

        return k * math.cos(x), k * math.sin(y)
