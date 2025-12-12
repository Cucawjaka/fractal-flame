from domain.entities.affine import Affine


def test_apply(affine: Affine) -> None:
    """Тест для проверки корректного применения афинного преобразования."""
    x, y = affine.apply(1, 1)

    assert x == 3.0  # noqa: PLR2004, S101
    assert y == 4.0  # noqa: PLR2004, S101
