from collections.abc import Generator as TGenerator
from multiprocessing.shared_memory import SharedMemory

import numpy as np
import numpy.typing as npt
import pytest
from numpy.random import Generator
from pytest_mock import MockerFixture

from domain.entities.affine import Affine
from domain.entities.flame_func import FlameFunc
from domain.entities.plot import Plot
from domain.entities.variations.eyefish import EyefishVariation
from domain.entities.variations.gaussian import GaussianVariation
from domain.entities.variations.handkerchief import HandkerchiefVariation
from domain.entities.variations.julia import JuliaVariation
from domain.entities.variations.linear import LinearVariation
from domain.entities.variations.rays import RaysVariation
from domain.entities.variations.spherical import Spherical


@pytest.fixture
def mock_generator(mocker: MockerFixture) -> Generator:
    """Фикстура для создания мока генератора случайных чисел."""
    mock_generator: MockerFixture = mocker.Mock(spec=Generator)
    mock_generator.integers.return_value = 0
    mock_generator.uniform.return_value = 0.5
    mock_generator.random.return_value = 1

    return mock_generator


@pytest.fixture
def affine() -> Affine:
    """Фикстура для создания экземпляра класса Affine."""
    return Affine(1.0, 0.0, 2.0, 0.0, 1.0, 3.0, 0.5)


@pytest.fixture
def linear() -> LinearVariation:
    """Фикстура для создания экземпляра класса LinearVariation."""
    return LinearVariation()


@pytest.fixture
def julia() -> JuliaVariation:
    """Фикстура для создания экземпляра класса JuliaVariation."""
    return JuliaVariation()


@pytest.fixture
def spherical() -> Spherical:
    """Фикстура для создания экземпляра класса Spherical."""
    return Spherical()


@pytest.fixture
def eyefish() -> EyefishVariation:
    """Фикстура для создания экземпляра класса EyefishVariation."""
    return EyefishVariation()


@pytest.fixture
def gaussian() -> GaussianVariation:
    """Фикстура для создания экземпляра класса GaussianVariation."""
    return GaussianVariation()


@pytest.fixture
def handkerchief() -> HandkerchiefVariation:
    """Фикстура для создания экземпляра класса HandkerchiefVariation."""
    return HandkerchiefVariation()


@pytest.fixture
def rays() -> RaysVariation:
    """Фикстура для создания экземпляра класса RaysVariation."""
    return RaysVariation(random_value=1)


@pytest.fixture
def flame_func(affine: Affine, linear: LinearVariation) -> FlameFunc:
    """Фикстура для создания экземпляра класса FlameFunc."""
    return FlameFunc([affine], [(linear, 1)], 1)


@pytest.fixture
def plot() -> Plot:
    """Фикстура для создания экземпляра класса Plot."""
    return Plot(100, 100)


@pytest.fixture
def shared_memory(
    plot: Plot,
) -> TGenerator[tuple[SharedMemory, SharedMemory], None, None]:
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
