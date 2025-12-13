import multiprocessing
from collections.abc import Callable
from pathlib import Path

import pytest

from domain.entities.affine import Affine
from domain.entities.palette import Palette
from domain.entities.variations.linear import LinearVariation
from domain.entities.variations.spherical import Spherical
from domain.interfaces.variation import IVariation
from domain.value_objects.params import Params


@pytest.fixture(scope="session", autouse=True)
def configure_multiprocessing() -> None:
    """Переключает multiprocessing на 'spawn' для корректной работы тестов."""
    multiprocessing.set_start_method("spawn", force=True)


@pytest.fixture
def benchmark_palette() -> Palette:
    """Фикстура для создания палитры цветов."""
    return Palette()


@pytest.fixture
def benchmark_affine_array() -> list[Affine]:
    """Фикстура для создания афинных преобразований."""
    return [
        Affine(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.5),
        Affine(0.5, 0.5, 0.0, 0.5, 0.5, 0.0, 0.3),
        Affine(-0.5, 0.5, 0.0, -0.5, -0.5, 0.0, 0.8),
    ]


@pytest.fixture
def benchmark_variations() -> list[tuple[IVariation, float]]:
    """Фикстура для создания вариаций."""
    return [
        (LinearVariation(), 0.6),
        (Spherical(), 0.4),
    ]


@pytest.fixture
def benchmark_params_factory(tmp_path: Path) -> Callable[[int], Params]:
    """Фабрика для создания параметров с разным количеством потоков."""

    def _create_params(threads: int) -> Params:
        output_file: Path = tmp_path / f"benchmark_{threads}_threads.png"

        return Params(
            width=800,
            height=600,
            seed=42,
            iteration_count=1000000,
            output_path=str(output_file),
            threads=threads,
            gamma=2.2,
            symmetry_level=1,
        )

    return _create_params
