from numpy.random import Generator

from domain.entities.variations.rays import RaysVariation


def test_update(rays: RaysVariation, mock_generator: Generator) -> None:
    """Тест для проверки применения вариации к точке."""
    x, y = rays.update(1, 1, mock_generator)

    assert x == -3.3083974472667573e-17  # noqa: PLR2004, S101
    assert y == -5.152523740601807e-17  # noqa: PLR2004, S101
