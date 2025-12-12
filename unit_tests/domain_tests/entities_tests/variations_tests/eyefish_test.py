from numpy.random import Generator

from domain.entities.variations.eyefish import EyefishVariation


def test_update(eyefish: EyefishVariation, mock_generator: Generator) -> None:
    """Тест для проверки применения вариации к точке."""
    x, y = eyefish.update(1, 1, mock_generator)

    assert x == 0.8284271247461902  # noqa: PLR2004, S101
    assert y == 0.8284271247461902  # noqa: PLR2004, S101
