from typing import TYPE_CHECKING

from numpy.random import Generator

from domain.entities.variations.julia import JuliaVariation
from domain.entities.variations.linear import LinearVariation
from infrastructure.input_data_producer import InputDataProducer

if TYPE_CHECKING:
    from domain.interfaces.variation import IVariation
    from domain.value_objects.params import Params


def test_create_params_from_json(
    data_producer_only_json_args: InputDataProducer,
) -> None:
    """Параметры берутся только из JSON конфига."""
    params: Params = data_producer_only_json_args.create_params()

    assert params.width == 800  # noqa: PLR2004, S101
    assert params.height == 600  # noqa: PLR2004, S101
    assert params.seed == 123  # noqa: PLR2004, S101
    assert params.iteration_count == 5000  # noqa: PLR2004, S101
    assert params.output_path == "test_output.png"  # noqa: S101
    assert params.threads == 4  # noqa: PLR2004, S101
    assert params.gamma == 2.5  # noqa: PLR2004, S101
    assert params.symmetry_level == 3  # noqa: PLR2004, S101


def test_create_params(
    data_producer_json_and_cli_args: InputDataProducer,
) -> None:
    """Параметры берутся из cli и json конфига."""
    params: Params = data_producer_json_and_cli_args.create_params()

    assert params.width == 100  # noqa: PLR2004, S101
    assert params.height == 200  # noqa: PLR2004, S101
    assert params.seed == 123  # noqa: PLR2004, S101
    assert params.iteration_count == 5000  # noqa: PLR2004, S101
    assert params.output_path == "test_output.png"  # noqa: S101
    assert params.threads == 4  # noqa: PLR2004, S101
    assert params.gamma == 2.5  # noqa: PLR2004, S101
    assert params.symmetry_level == 3  # noqa: PLR2004, S101


def test_create_variations_from_json(
    data_producer_only_json_args: InputDataProducer,
    mock_generator: Generator,
) -> None:
    """Вариации берутся только из JSON конфига."""
    variations = data_producer_only_json_args.create_variations(mock_generator)

    assert len(variations) == 1  # noqa: S101
    assert variations[0][1] == 1  # noqa: S101
    assert isinstance(variations[0][0], LinearVariation)  # noqa: S101


def test_create_variations(
    data_producer_json_and_cli_args: InputDataProducer,
    mock_generator: Generator,
) -> None:
    """Вариации берутся из cli и json конфига."""
    variations: list[tuple[IVariation, float]] = (
        data_producer_json_and_cli_args.create_variations(mock_generator)
    )

    assert len(variations) == 1  # noqa: S101
    assert variations[0][1] == 0.8  # noqa: PLR2004, S101
    assert isinstance(variations[0][0], JuliaVariation)  # noqa: S101


def test_create_affines_from_json(
    data_producer_only_json_args: InputDataProducer,
    mock_generator: Generator,
) -> None:
    """Афинные преобразования берутся из JSON."""
    affines = data_producer_only_json_args.create_affines(mock_generator)

    assert len(affines) == 1  # noqa: S101
    assert affines[0].a == 0.5  # noqa: PLR2004, S101
    assert affines[0].e == 0.5  # noqa: PLR2004, S101


def test_create_affines(
    data_producer_json_and_cli_args: InputDataProducer,
    mock_generator: Generator,
) -> None:
    """Афинные преобразования берутся из cli и json конфига."""
    affines = data_producer_json_and_cli_args.create_affines(mock_generator)

    assert len(affines) == 1  # noqa: S101
    assert affines[0].a == 1.0  # noqa: S101
    assert affines[0].e == 1.0  # noqa: S101
