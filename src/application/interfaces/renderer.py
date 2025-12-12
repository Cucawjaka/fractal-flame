from typing import Protocol

from domain.entities.plot import Plot
from domain.value_objects.params import Params

CHUNK_SIZE = 100_000


class IRenderer(Protocol):
    """Стратегия заполнения гистограммы фрактала."""

    def render(self, params: Params) -> Plot:
        """Вычисляет гистограмму.

        Args:
            params (Params): параметры генерации

        Returns:
            Plot: сгенерированная гистограмма

        """
        ...
