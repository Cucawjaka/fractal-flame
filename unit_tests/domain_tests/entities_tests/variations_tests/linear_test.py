from numpy.random import Generator

from domain.entities.variations.linear import LinearVariation


def test_update(linear: LinearVariation, mock_generator: Generator) -> None:
    """Тест для проверки применения вариации к точке."""
    x, y = linear.update(1, 1, mock_generator)

    assert x == 1  # noqa: S101
    assert y == 1  # noqa: S101
