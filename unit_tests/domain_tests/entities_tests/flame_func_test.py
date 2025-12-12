from numpy.random import Generator

from domain.entities.flame_func import FlameFunc


def test_apply(flame_func: FlameFunc, mock_generator: Generator) -> None:
    """Тест для проверки корректного применения функции к точке."""
    x, y, c = flame_func.apply(1, 1, 1, mock_generator)

    assert x == 3.0  # noqa: PLR2004, S101
    assert y == 4.0  # noqa: PLR2004, S101
    assert c == 0.75  # noqa: PLR2004, S101
