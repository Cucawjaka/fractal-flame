import pytest

from domain.value_objects.params import Params
from exceptions.domain_errors import InvalidParamsError


@pytest.mark.parametrize(
    (
        "width",
        "height",
        "seed",
        "iteration_count",
        "output_path",
        "threads",
        "gamma",
        "symmetry_level",
    ),
    [
        (0, 1, 1, 1, "picture.png", 1, 1, 1),
        (1, 0, 1, 1, "picture.png", 1, 1, 1),
        (1, 1, 1, 0, "picture.png", 1, 1, 1),
        (1, 1, 1, 1, "picture.txt", 1, 1, 1),
        (1, 1, 1, 1, "picture.png", 0, 1, 1),
        (1, 1, 1, 1, "picture.png", 1, 0, 1),
        (1, 1, 1, 1, "picture.png", 1, 1, 0),
    ],
)
def test_params_validation_with_error(  # noqa: PLR0913
    width: int,
    height: int,
    seed: int,
    iteration_count: int,
    output_path: str,
    threads: int,
    gamma: float | None,
    symmetry_level: int,
) -> None:
    """Проверяет валидацию при созлании экземпляра класса Params."""
    with pytest.raises(InvalidParamsError):
        Params(
            width,
            height,
            seed,
            iteration_count,
            output_path,
            threads,
            gamma,
            symmetry_level,
        )
