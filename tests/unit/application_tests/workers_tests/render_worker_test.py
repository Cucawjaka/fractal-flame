from multiprocessing.shared_memory import SharedMemory
from queue import Queue

import numpy as np

from application.dto.worker_info import WorkerInfo
from application.workers.render_worker import render_worker
from domain.entities.affine import Affine
from domain.entities.palette import Palette
from domain.interfaces.variation import IVariation
from domain.value_objects.params import Params


def test_updating_queue(
    queue: Queue,
    multiprocessing_params: Params,
    affine_array: list[Affine],
    variations: list[tuple[IVariation, float]],
    palette: Palette,
    shared_memory: tuple[SharedMemory, SharedMemory],
) -> None:
    """Проверяет, что воркер отправляет сообщения в очередь."""
    shm_hits, shm_colors = shared_memory
    worker_info: WorkerInfo = WorkerInfo(shm_hits.name, shm_colors.name, 0.0, 0.0, 0.5)

    render_worker(
        0, queue, worker_info, multiprocessing_params, affine_array, variations, palette
    )

    assert queue.qsize() > 0


def test_updating_shared_memory(
    queue: Queue,
    multiprocessing_params: Params,
    affine_array: list[Affine],
    variations: list[tuple[IVariation, float]],
    palette: Palette,
    shared_memory: tuple[SharedMemory, SharedMemory],
) -> None:
    """Проверяет, что воркер обновляет общую память."""
    shm_hits, shm_colors = shared_memory
    info = WorkerInfo(shm_hits.name, shm_colors.name, 0.0, 0.0, 0.5)

    render_worker(
        0, queue, info, multiprocessing_params, affine_array, variations, palette
    )

    hits = np.ndarray(
        (multiprocessing_params.height, multiprocessing_params.width),
        dtype=np.uint32,
        buffer=shm_hits.buf,
    )
    colors = np.ndarray(
        (multiprocessing_params.height, multiprocessing_params.width, 3),
        dtype=np.float32,
        buffer=shm_hits.buf,
    )

    assert hits.sum() > 0
    assert colors.sum() > 0
