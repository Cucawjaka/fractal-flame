from numpy.random import Generator

from domain.entities.variations.gaussian import GaussianVariation


def test_update(gaussian: GaussianVariation, mock_generator: Generator) -> None:
    """Тест для проверки применения вариации к точке."""
    x, y = gaussian.update(0, 0, mock_generator)

    assert x == 2  # noqa: PLR2004, S101
    assert y == -4.898587196589413e-16  # noqa: PLR2004, S101
