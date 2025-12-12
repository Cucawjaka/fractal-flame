from typing import Any

import pytest
from numpy.random import Generator
from pytest_mock import MockerFixture

from application.factories.variation import VariationFactory
from infrastructure.input_data_producer import InputDataProducer
from infrastructure.params_parsers.cli_parser import CustomArgsParser
from infrastructure.params_parsers.json_parser import JsonParser


@pytest.fixture
def mock_generator(mocker: MockerFixture) -> Generator:
    """Фикстура для создания мока генератора случайных чисел."""
    mock_generator: MockerFixture = mocker.Mock(spec=Generator)
    mock_generator.integers.return_value = 0
    mock_generator.uniform.return_value = 0.5
    mock_generator.random.return_value = 1

    return mock_generator


@pytest.fixture
def cli_parser() -> CustomArgsParser:
    """Фикстура для создания обьекта CustomArgsParser."""
    return CustomArgsParser.configure_parser()


@pytest.fixture
def json_parser() -> JsonParser:
    """Фикстура для создания обьекта JsonParser."""
    return JsonParser()


@pytest.fixture
def variation_factory() -> VariationFactory:
    """Фикстура для создания обьекта VariationFactory."""
    return VariationFactory()


@pytest.fixture
def json_config_data() -> dict[str, Any]:
    """Полный JSON конфиг."""
    return {
        "size": {"width": 800, "height": 600},
        "seed": 123,
        "iteration_count": 5000,
        "output_path": "test_output.png",
        "threads": 4,
        "gamma_correction": True,
        "gamma": 2.5,
        "symmetry_level": 3,
        "functions": [
            {"name": "linear", "weight": 1.0},
        ],
        "affine_params": [{"a": 0.5, "b": 0.0, "c": 0.0, "d": 0.0, "e": 0.5, "f": 0.0}],
    }


@pytest.fixture
def data_producer_only_json_args(
    mocker: MockerFixture,
    json_parser: JsonParser,
    variation_factory: VariationFactory,
    json_config_data: dict[str, Any],
) -> InputDataProducer:
    """Созлание обьекта InputDataProducer с параметрами только из JSON конфига."""
    mock_cli_parser: MockerFixture = mocker.Mock(spec=CustomArgsParser)
    mock_cli_parser.parse_args.return_value = mocker.Mock(
        config="config.json",
        width=None,
        height=None,
        seed=None,
        iteration_count=None,
        output_path=None,
        threads=None,
        affine_params=None,
        functions=None,
        gamma_correction=True,
        gamma=None,
        symmetry_level=None,
    )

    mocker.patch.object(json_parser, "parse_args", return_value=json_config_data)

    return InputDataProducer(mock_cli_parser, json_parser, variation_factory)


@pytest.fixture
def data_producer_json_and_cli_args(
    mocker: MockerFixture,
    json_parser: JsonParser,
    variation_factory: VariationFactory,
    json_config_data: dict[str, Any],
) -> InputDataProducer:
    """Фикстура для созлания обьекта InputDataProducer."""
    mock_cli_parser: MockerFixture = mocker.Mock(spec=CustomArgsParser)
    mock_cli_parser.parse_args.return_value = mocker.Mock(
        config="config.json",
        width=100,
        height=200,
        seed=None,
        iteration_count=None,
        output_path=None,
        threads=None,
        affine_params="1.0,0.0,0.0,0.0,1.0,0.0",
        functions="julia:0.8",
        gamma_correction=None,
        gamma=None,
        symmetry_level=None,
    )

    mocker.patch.object(json_parser, "parse_args", return_value=json_config_data)

    return InputDataProducer(mock_cli_parser, json_parser, variation_factory)
