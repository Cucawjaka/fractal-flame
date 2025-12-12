import logging
from multiprocessing.shared_memory import SharedMemory

import numpy as np
import numpy.typing as npt
import pytest

from domain.entities.plot import Plot


def test_update(plot: Plot) -> None:
    """Проверяет корректное обновление точки на графике."""
    plot.update(0, 0, (100, 150, 200))

    x, y = plot._convert_point_to_pixel(0.0, 0.0)  # type: ignore  # noqa: PGH003, SLF001

    assert plot._hits[x, y] == 1  # noqa: S101, SLF001
    assert plot._colors[y, x, 0] == 100  # noqa: PLR2004, S101, SLF001
    assert plot._colors[y, x, 1] == 150  # noqa: PLR2004, S101, SLF001
    assert plot._colors[y, x, 2] == 200  # noqa: PLR2004, S101, SLF001


def test_update_with_invalid_point(plot: Plot) -> None:
    """Проверяет, что точки вне границ игнорируются."""
    initial_hits: npt.NDArray[np.uint32] = plot._hits.copy()  # noqa: SLF001

    plot.update(10, 10, (100, 100, 100))

    assert np.array_equal(plot._hits, initial_hits)  # noqa: S101, SLF001


def test_post_update_without_gamma(plot: Plot) -> None:
    """Проверяет работу post_update без гамма-коррекции."""
    plot.update(0, 0.0, (100, 150, 200))
    x, y = plot._convert_point_to_pixel(0, 0)  # type: ignore  # noqa: PGH003, SLF001

    plot.post_update()

    assert plot._colors[y, x, 0] == pytest.approx(127.5, abs=1)  # noqa: S101, SLF001
    assert plot._colors[y, x, 1] == pytest.approx(191.25, abs=1)  # noqa: S101, SLF001
    assert plot._colors[y, x, 2] == pytest.approx(255.0, abs=1)  # noqa: S101, SLF001


def test_post_update_with_gamma(plot: Plot) -> None:
    """Проверяет работу post_update с гамма-коррекцией."""
    plot.update(0, 0, (100, 150, 200))
    x, y = plot._convert_point_to_pixel(0, 0)  # type: ignore  # noqa: PGH003, SLF001

    plot.post_update(2.2)

    assert plot._colors[y, x, 0] == pytest.approx(185.9, abs=1)  # noqa: S101, SLF001
    assert plot._colors[y, x, 1] == pytest.approx(223.7, abs=1)  # noqa: S101, SLF001
    assert plot._colors[y, x, 2] == pytest.approx(255.0, abs=1)  # noqa: S101, SLF001


def test_post_update_with_warning(plot: Plot, caplog: pytest.LogCaptureFixture) -> None:
    """Проверка предупреждения при нулевых цветах."""
    with caplog.at_level(logging.WARNING):
        plot.post_update()


def test_plot(plot: Plot) -> None:
    """Проверяет корректный возврат графика."""
    plot.update(0, 0, (100, 150, 200))
    x, y = plot._convert_point_to_pixel(0, 0)  # type: ignore  # noqa: PGH003, SLF001

    result = plot.plot

    assert result.dtype == np.uint8  # noqa: S101
    assert result.shape == (plot._height, plot._width, 3)  # noqa: S101, SLF001
    assert plot._hits[y, x] == 1  # noqa: S101, SLF001
    assert plot._colors[y, x, 0] == 100  # noqa: PLR2004, S101, SLF001
    assert plot._colors[y, x, 1] == 150  # noqa: PLR2004, S101, SLF001
    assert plot._colors[y, x, 2] == 200  # noqa: PLR2004, S101, SLF001


def test_shared_memory_context(
    shared_memory: tuple[SharedMemory, SharedMemory],
) -> None:
    """Проверка создания обьекта Plot из общей памяти."""
    shm_hits, shm_colors = shared_memory

    with Plot.shared_memory_context(shm_hits.name, shm_colors.name, 100, 100) as plot:
        assert plot._height == 100  # noqa: PLR2004, S101, SLF001
        assert plot._width == 100  # noqa: PLR2004, S101, SLF001

        assert plot._hits[50, 50] == 1  # noqa: S101, SLF001
        assert plot._colors[50, 50, 0] == 150  # noqa: PLR2004, S101, SLF001
        assert plot._colors[50, 50, 1] == 150  # noqa: PLR2004, S101, SLF001
        assert plot._colors[50, 50, 2] == 150  # noqa: PLR2004, S101, SLF001


def test_get_memories_sizes(plot: Plot) -> None:
    """Проверяет корректное получение размеров матриц."""
    hits_size, colors_size = plot.get_memories_sizes()

    assert hits_size == 40_000  # noqa: PLR2004, S101
    assert colors_size == 120_000  # noqa: PLR2004, S101


def test_merge_plot(plot: Plot) -> None:
    """Проверка обьединения графиков."""
    plot.update(0, 0, (100, 150, 200))

    hits = np.ones((100, 100), dtype=np.uint32)
    colors = np.full((100, 100, 3), 50, dtype=np.float32)

    plot.merge_plot(hits, colors)

    x, y = plot._convert_point_to_pixel(0, 0)  # type: ignore  # noqa: PGH003, SLF001

    assert plot._hits[y, x] == 2  # noqa: PLR2004, S101, SLF001
    assert plot._colors[y, x, 0] == 150  # noqa: PLR2004, S101, SLF001
    assert plot._colors[y, x, 1] == 200  # noqa: PLR2004, S101, SLF001
    assert plot._colors[y, x, 2] == 250  # noqa: PLR2004, S101, SLF001
