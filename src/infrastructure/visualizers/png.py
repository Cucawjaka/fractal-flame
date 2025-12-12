from PIL import Image

from domain.entities.plot import Plot


class PNGVisualizer:
    """Класс для визуализации гистограммы в формате 'png'."""

    def create_image(self, plot: Plot, path: str) -> None:
        """Создает и сохраняет png.

        Args:
            plot (Plot): гистограмма
            path (str): путь для сохранения

        """
        image: Image.Image = Image.fromarray(plot.plot, mode="RGB")

        image.save(path)
