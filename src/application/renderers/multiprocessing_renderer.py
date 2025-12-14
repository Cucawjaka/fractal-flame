import logging
import threading
from multiprocessing import Manager, Pool
from multiprocessing.shared_memory import SharedMemory
from typing import TYPE_CHECKING

import numpy as np
import numpy.typing as npt
from numpy.random import PCG64, Generator

from application.dto.worker_info import WorkerInfo
from application.workers.render_logger import render_logger
from application.workers.render_worker import render_worker
from domain.entities.affine import Affine
from domain.entities.palette import Palette
from domain.entities.plot import CHANNELS, Plot
from domain.interfaces.variation import IVariation
from domain.value_objects.params import Params

if TYPE_CHECKING:
    from multiprocessing.managers import SyncManager
    from queue import Queue

logger = logging.getLogger(__name__)


class MultiprocessingRenderer:
    """Класс для многопоточного заполнения гистограммы фрактала."""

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

    def render(self, params: Params) -> Plot:
        """Вычисляет гистограмму.

        Args:
            params (Params): параметры генерации

        Returns:
            Plot: сгенерированная гистограмма

        """
        logger.info("Start rendering")

        manager: SyncManager = Manager()
        queue: Queue = manager.Queue()

        self._generator = Generator(PCG64(params.seed))
        plot: Plot = Plot(params.height, params.width)
        cur_x, cur_y = plot.get_random_point(self._generator)
        cur_c: float = self._generator.random()

        shms: list[tuple[SharedMemory, SharedMemory]] = self._create_shms(plot, params)

        try:
            args = [
                (
                    i,
                    queue,
                    WorkerInfo(shms[i][0].name, shms[i][1].name, cur_x, cur_y, cur_c),
                    params,
                    self._affine_array,
                    self._variations,
                    self._palette,
                )
                for i in range(params.threads)
            ]

            logger_thread: threading.Thread = threading.Thread(
                target=render_logger,
                args=(queue, params.iteration_count, params.threads),
            )
            logger_thread.start()

            with Pool(params.threads) as pool:
                pool.starmap(render_worker, args)
            queue.put(None)
            logger_thread.join()

            self._merge_shms(shms, plot, (params.height, params.width))

            logger.info("Start plot improving")
            plot.post_update(params.gamma)
        finally:
            self._clear_shms(shms)

        return plot

    def _merge_shms(
        self,
        shms: list[tuple[SharedMemory, SharedMemory]],
        plot: Plot,
        shape: tuple[int, int],
    ) -> None:
        for shm_hits, shm_colors in shms:
            hits: npt.NDArray[np.uint32] = np.ndarray(
                shape, dtype=np.uint32, buffer=shm_hits.buf, offset=0
            )
            colors: npt.NDArray[np.float32] = np.ndarray(
                (*shape, CHANNELS), dtype=np.float32, buffer=shm_colors.buf, offset=0
            )

            plot.merge_plot(hits, colors)

    def _create_shms(
        self, plot: Plot, params: Params
    ) -> list[tuple[SharedMemory, SharedMemory]]:
        hits_memory_size, colors_memory_size = plot.get_memories_sizes()
        shms: list[tuple[SharedMemory, SharedMemory]] = []

        for _ in range(params.threads):
            shm_hits: SharedMemory = SharedMemory(create=True, size=hits_memory_size)
            shm_colors: SharedMemory = SharedMemory(
                create=True, size=colors_memory_size
            )

            hits: npt.NDArray[np.uint32] = np.ndarray(
                (params.height, params.width),
                dtype=np.uint32,
                buffer=shm_hits.buf,
                offset=0,
            )
            hits.fill(0)
            colors: npt.NDArray[np.float32] = np.ndarray(
                (params.height, params.width, CHANNELS),
                dtype=np.float32,
                buffer=shm_colors.buf,
                offset=0,
            )
            colors.fill(0)

            shms.append((shm_hits, shm_colors))

        return shms

    def _clear_shms(self, shms: list[tuple[SharedMemory, SharedMemory]]) -> None:
        for shm_hits, shm_colors in shms:
            shm_hits.unlink()
            shm_colors.unlink()
