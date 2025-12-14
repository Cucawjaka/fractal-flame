import logging
from collections.abc import Generator as TGenerator
from contextlib import contextmanager
from multiprocessing import shared_memory

import numpy as np
import numpy.typing as npt
from numpy.random import Generator

XMIN = -2.0
XMAX = 2
YMIN = -2.0
YMAX = 2

CHANNELS = 3


logger = logging.getLogger(__name__)


class Plot:
    """Класс для представления гистограммы точек."""

    def __init__(
        self,
        height: int,
        width: int,
    ) -> None:
        self._height: int = height
        self._width: int = width

        self._hits: npt.NDArray[np.uint32] = np.zeros((height, width), dtype=np.uint32)
        self._colors: npt.NDArray[np.float32] = np.zeros(
            (height, width, CHANNELS), dtype=np.float32
        )

        self._shm_colors: shared_memory.SharedMemory | None = None
        self._shm_hits: shared_memory.SharedMemory | None = None

    def get_random_point(self, generator: Generator) -> tuple[float, float]:
        """Возвращает случайную точку.

        Returns:
            tuple[float, float]: кортеж, представляющий точку

        """
        return generator.uniform(XMIN, XMAX), generator.uniform(YMIN, YMAX)

    def update(self, x: float, y: float, color: tuple[float, float, float]) -> None:
        """Обновляет гистограмму, добавляя в нее информацию о новой точке.

        Args:
            x (float): координата точки по оси x
            y (float): координата точки по оси y
            color (tuple[float, float, float]): цвет точки (rgb)

        """
        if pixel := self._convert_point_to_pixel(x, y):
            if not self._validate_pixel(pixel):
                return

            x, y = pixel
            self._hits[y, x] += 1
            self._colors[y, x, 0] += color[0]
            self._colors[y, x, 1] += color[1]
            self._colors[y, x, 2] += color[2]

    def post_update(self, gamma: float | None = None) -> None:
        """Обработка гистограммы перед сохранением."""
        mask: npt.NDArray[np.bool_] = self._hits > 0
        self._colors[mask] *= (np.log1p(self._hits[mask]) / self._hits[mask])[
            :, np.newaxis
        ]

        max_color: np.float32 = self._colors.max()
        if max_color > 0:
            self._colors /= max_color
        else:
            logger.warning("The values of all colors are 0")

        if gamma:
            np.power(self._colors, 1 / gamma, out=self._colors)

        self._colors *= 255

    @property
    def plot(self) -> npt.NDArray[np.uint8]:
        """Возращет график пикселей, готовый для сохранения.

        Returns:
            npt.NDArray[np.uint8]: матрица пикселей

        """
        result: npt.NDArray[np.float32] = np.clip(self._colors, 0, 255)
        return result.astype(np.uint8)

    def _validate_pixel(self, pixel: tuple[int, int]) -> bool:
        return 0 <= pixel[0] < self._width and 0 <= pixel[1] < self._height

    def _convert_point_to_pixel(self, x: float, y: float) -> tuple[int, int] | None:
        """Переводит координаты точки в координаты пикселя.

        Args:
            x (float): координата точки по оси x
            y (float): координата точки по оси y

        Returns:
            tuple[int, int] | None: координаты пикселя (если он существует)

        """
        if XMIN <= x <= XMAX and YMIN <= y <= YMAX:
            pixel_x: int = self._width - int(self._width * (XMAX - x) / (XMAX - XMIN))

            pixel_y: int = int(self._height * (YMAX - y) / (YMAX - YMIN))
            return pixel_x, pixel_y
        return None

    @classmethod
    @contextmanager
    def shared_memory_context(
        cls, shm_hits_name: str, shm_colors_name: str, height: int, width: int
    ) -> TGenerator["Plot", None, None]:
        """Контектсный менеджер для работы с SharedMemory.

        Yields:
            Plot: график, подключенный к общей памяти

        """
        plot: Plot = cls._from_shared_memory(
            shm_hits_name, shm_colors_name, height, width
        )

        try:
            yield plot
        finally:
            plot._clear_shms()  # noqa: SLF001

    @classmethod
    def _from_shared_memory(
        cls,
        shm_hits_name: str,
        shm_colors_name: str,
        height: int,
        width: int,
    ) -> "Plot":
        """СОздает экземпляр класса, подключенный к общей памяти.

        Args:
            shm_hits_name (str): имя общей памяти для графика попаданий
            shm_colors_name (str): имя общей памяти для графика цветов
            height (int): размер графика по оси y
            width (int): размер графика по оси x

        Returns:
            Plot: график, подключенный к общей памяти

        """
        plot: Plot = cls.__new__(cls)

        plot._height = height  # noqa: SLF001
        plot._width = width  # noqa: SLF001

        plot._shm_hits = shared_memory.SharedMemory(shm_hits_name)  # noqa: SLF001
        plot._shm_colors = shared_memory.SharedMemory(shm_colors_name)  # noqa: SLF001

        plot._hits = np.ndarray(  # noqa: SLF001
            shape=(height, width),
            dtype=np.uint32,
            buffer=plot._shm_hits.buf,  # noqa: SLF001
            offset=0,
        )

        plot._colors = np.ndarray(  # noqa: SLF001
            shape=(height, width, CHANNELS),
            dtype=np.float32,
            buffer=plot._shm_colors.buf,  # noqa: SLF001
            offset=0,
        )

        return plot

    def _clear_shms(self) -> None:
        """Закрывает доступ к общей памяти."""
        if self._shm_hits:
            self._shm_hits.close()
        if self._shm_colors:
            self._shm_colors.close()

    def get_memories_sizes(self) -> tuple[int, int]:
        """Возвращает размер гистограмм в байтах.

        Returns:
            tuple[int, int]: размеры гистограммы попаданий, размер гистограммы цветов

        """
        return self._hits.nbytes, self._colors.nbytes

    def merge_plot(
        self, hits: npt.NDArray[np.uint32], colors: npt.NDArray[np.float32]
    ) -> None:
        """Сливает два графика.

        Args:
            hits (npt.NDArray[np.uint32]): гистограмма попаданий
            colors (npt.NDArray[np.float32]): гистограммаа цветов

        """
        self._hits += hits
        self._colors += colors
