import multiprocessing

import pytest

from application.renderers.simple_renderer import SimpleRenderer
from domain.entities.affine import Affine
from domain.entities.palette import Palette
from domain.entities.variations.linear import LinearVariation
from domain.interfaces.variation import IVariation
from domain.value_objects.params import Params


@pytest.fixture
def palette() -> Palette:
    """Фикстура для создания палитры цветов."""
    return Palette()


@pytest.fixture
def affine_array() -> list[Affine]:
    """Фиестура для создания списка афинных преобразований."""
    return [
        Affine(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.5),
        Affine(0.5, 0.5, 0.0, 0.5, 0.5, 0.0, 0.3),
    ]


@pytest.fixture
def variations() -> list[tuple[IVariation, float]]:
    """Фикстура для создания вариаций с весами."""
    return [(LinearVariation(), 1.0)]


@pytest.fixture
def simple_params() -> Params:
    """Фискстура для создания параметров для однопоточныx тестов."""
    return Params(
        width=50,
        height=50,
        seed=42,
        iteration_count=500,
        output_path="test.png",
        threads=1,
        gamma=2.2,
        symmetry_level=1,
    )


@pytest.fixture
def multiprocessing_params() -> Params:
    """Фискстура для создания параметров для многопоточных тестов."""
    return Params(
        width=50,
        height=50,
        seed=42,
        iteration_count=1000,
        output_path="test.png",
        threads=4,
        gamma=2.2,
        symmetry_level=1,
    )


@pytest.fixture
def simple_renderer(
    palette: Palette,
    affine_array: list[Affine],
    variations: list[tuple[IVariation, float]],
) -> SimpleRenderer:
    """Экземпляр SimpleRenderer для тестов."""
    return SimpleRenderer(palette, affine_array, variations)


@pytest.fixture(scope="session", autouse=True)
def configure_multiprocessing() -> None:
    """Переключает multiprocessing на 'spawn' для корректной работы тестов."""
    multiprocessing.set_start_method("spawn", force=True)
