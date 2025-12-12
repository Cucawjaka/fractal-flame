import math
from abc import ABC, abstractmethod

from numpy.random import Generator

EPS = 1e-10


class IVariation(ABC):
    """Абстрактный класс для представления вариации."""

    def __init__(self, **kwargs: float) -> None:  # noqa: ARG002
        super().__init__()

    @abstractmethod
    def update(
        self, x: float, y: float, generator: Generator, **kwargs: float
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

    def _theta(self, x: float, y: float) -> float:
        return math.atan2(y, x)

    def _r(self, x: float, y: float) -> float:
        return (x * x + y * y) ** (1 / 2)
