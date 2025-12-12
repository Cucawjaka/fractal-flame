from numpy.random import Generator

from domain.entities.variations.handkerchief import HandkerchiefVariation


def test_update(handkerchief: HandkerchiefVariation, mock_generator: Generator) -> None:
    """Тест для проверки применения вариации к точке."""
    x, y = handkerchief.update(1, 1, mock_generator)

    assert x == 1.1437096407581102  # noqa: PLR2004, S101
    assert y == 1.14370964075811  # noqa: PLR2004, S101
