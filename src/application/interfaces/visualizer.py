from typing import Protocol

from domain.entities.plot import Plot


class IVizualiser(Protocol):
    """Класс для визуализации гистограммы."""

    def create_image(self, plot: Plot, path: str) -> None:
        """Создает и сохраняет png.

        Args:
            plot (Plot): гистограмма
            path (str): путь для сохранения

        """
