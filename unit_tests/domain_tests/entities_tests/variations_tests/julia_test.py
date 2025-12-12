from numpy.random import Generator

from domain.entities.variations.julia import JuliaVariation


def test_update(julia: JuliaVariation, mock_generator: Generator) -> None:
    """Тест для проверки применения вариации к точке."""
    x, y = julia.update(1, 1, mock_generator)

    assert x == 0.8408964152537146  # noqa: PLR2004, S101
    assert y == 0.8408964152537144  # noqa: PLR2004, S101
