from collections.abc import Generator
from multiprocessing import Manager
from multiprocessing.shared_memory import SharedMemory
from queue import Queue
from typing import TYPE_CHECKING

import numpy as np
import pytest

from domain.entities.plot import Plot

if TYPE_CHECKING:
    import numpy.typing as npt


@pytest.fixture
def queue() -> Queue:
    """Фикстура для создания очереди."""
    manager = Manager()
    return manager.Queue()


@pytest.fixture
def plot() -> Plot:
    """Фикстура для создания экземпляра класса Plot."""
    return Plot(100, 100)


@pytest.fixture
def shared_memory(
    plot: Plot,
) -> Generator[tuple[SharedMemory, SharedMemory], None, None]:
    """Фикстура для создания и очистки общей памяти."""
    hits_size, colors_size = plot.get_memories_sizes()

    shm_hits: SharedMemory = SharedMemory(create=True, size=hits_size)
    shm_colors: SharedMemory = SharedMemory(create=True, size=colors_size)

    hits: npt.NDArray[np.uint32] = np.ndarray(
        (100, 100), dtype=np.uint32, buffer=shm_hits.buf
    )
    hits.fill(1)
    colors: npt.NDArray[np.float32] = np.ndarray(
        (100, 100, 3), dtype=np.float32, buffer=shm_colors.buf
    )
    colors.fill(150)

    yield shm_hits, shm_colors

    shm_hits.close()
    shm_hits.unlink()
    shm_colors.close()
    shm_colors.unlink()
