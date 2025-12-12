from numpy.random import Generator

from domain.entities.variations.spherical import Spherical


def test_update(spherical: Spherical, mock_generator: Generator) -> None:
    """Тест для проверки применения вариации к точке."""
    x, y = spherical.update(1, 1, mock_generator)

    assert x == 0.4999999999999999  # noqa: PLR2004, S101
    assert y == 0.4999999999999999  # noqa: PLR2004, S101
