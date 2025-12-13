import logging
import time

from numpy.random import PCG64, Generator

from application.interfaces.renderer import CHUNK_SIZE
from domain.entities.affine import Affine
from domain.entities.flame_func import FlameFunc
from domain.entities.palette import Palette
from domain.entities.plot import Plot
from domain.interfaces.variation import IVariation
from domain.value_objects.params import Params

logger = logging.getLogger(__name__)

LOG_INTERVAL_IN_SECONDS = 7.0


class SimpleRenderer:
    """Класс для однопоточного заполнения гистограммы фрактала."""

    def __init__(
        self,
        palette: Palette,
        affine_array: list[Affine],
        variations: list[tuple[IVariation, float]],
    ) -> None:
        self._palette: Palette = palette
        self._affine_array: list[Affine] = affine_array
        self._variations: list[tuple[IVariation, float]] = variations
        self._generator: Generator | None = None

        self._prev_log_time: float = 0.0

    def render(
        self,
        params: Params,
    ) -> Plot:
        """Вычисляет гистограмму.

        Args:
            params (Params): параметры генерации

        Returns:
            Plot: сгенерированная гистограмма

        """
        logger.info("Start rendering")
        self._generator = Generator(PCG64(params.seed))
        plot: Plot = Plot(params.height, params.width)

        cur_x, cur_y = plot.get_random_point(self._generator)
        cur_c: float = self._generator.random()

        flame_func: FlameFunc = FlameFunc(
            self._affine_array, self._variations, params.symmetry_level
        )

        for _ in range(20):
            cur_x, cur_y, cur_c = flame_func.apply(cur_x, cur_y, cur_c, self._generator)

        iterations_done: int = 0

        while iterations_done < params.iteration_count:
            rest_iterations: int = params.iteration_count - iterations_done
            current_chunk: int = min(CHUNK_SIZE, rest_iterations)

            for _ in range(current_chunk):
                cur_x, cur_y, cur_c = flame_func.apply(
                    cur_x, cur_y, cur_c, self._generator
                )

                plot.update(cur_x, cur_y, self._palette.get_rgb(cur_c))

            iterations_done += current_chunk
            self._print_log(iterations_done, params.iteration_count)
        logger.info("All iterations have been done")

        logger.info("Start plot improving")
        plot.post_update(params.gamma)

        return plot

    def _print_log(self, iterations_done: int, iteration_count: int) -> None:
        cur_time: float = time.time()

        if cur_time - self._prev_log_time >= LOG_INTERVAL_IN_SECONDS:
            percent_done: float = iterations_done / iteration_count * 100
            logger.info(f"Progress {percent_done:.1f}%")
            self._prev_log_time = cur_time
