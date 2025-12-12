from typing import Any

from numpy.random import Generator

from application.factories.variation import VariationFactory
from application.interfaces.input_data_producer import (
    AFFINE_PARAMS_QUANTITY,
    AFFINES_LIST,
    GAMMA,
    HEIGHT,
    ITERATION_COUNT,
    OUTPUT_PATH,
    SEED,
    SYMMETRY_LEVEL,
    THREADS,
    VARIATIONS_LIST,
    WIDTH,
)
from domain.entities.affine import Affine
from domain.interfaces.variation import IVariation
from domain.value_objects.params import Params
from exceptions.domain_errors import InvalidAffineParamsError
from infrastructure.params_parsers.cli_parser import CustomArgsParser
from infrastructure.params_parsers.json_parser import JsonParser


class InputDataProducer:
    """Класс для обработки входных данных программы."""

    def __init__(
        self,
        cli_parser: CustomArgsParser,
        config_parser: JsonParser,
        variation_factory: VariationFactory,
    ) -> None:
        self._cli_args: dict[str, Any] = vars(cli_parser.parse_args())

        if config_path := self._cli_args.get("config"):
            self._config: dict[str, Any] = config_parser.parse_args(config_path)
        else:
            self._config: dict[str, Any] = {}

        self._variation_factory = variation_factory

    def create_params(self) -> Params:
        """Создает обьект Params из аргументов cli и конфига.

        Returns:
            Params: параметры генерации

        Raises:
            InvalidParamsError: некорректные значения параметров

        """
        width: int = (
            self._cli_args.get("width")
            or self._config.get("size", {}).get("width")
            or WIDTH
        )
        height: int = (
            self._cli_args.get("height")
            or self._config.get("size", {}).get("height")
            or HEIGHT
        )
        seed: int = self._cli_args.get("seed") or self._config.get("seed") or SEED
        iteration_count: int = (
            self._cli_args.get("iteration_count")
            or self._config.get("iteration_count")
            or ITERATION_COUNT
        )
        output_path: str = (
            self._cli_args.get("output_path")
            or self._config.get("output_path")
            or OUTPUT_PATH
        )
        threads: int = (
            self._cli_args.get("threads") or self._config.get("threads") or THREADS
        )
        if self._cli_args.get("gamma_correction") or self._config.get(
            "gamma_correction"
        ):
            gamma: float | None = (
                self._cli_args.get("gamma") or self._config.get("gamma") or GAMMA
            )
        else:
            gamma: float | None = None

        symmetry_level: int = (
            self._cli_args.get("symmetry_level")
            or self._config.get("symmetry_level")
            or SYMMETRY_LEVEL
        )

        return Params(
            width,
            height,
            seed,
            iteration_count,
            output_path,
            threads,
            gamma,
            symmetry_level,
        )

    def create_variations(self, generator: Generator) -> list[tuple[IVariation, float]]:
        """Создает список вариаций из аргументов.

        Returns:
            list[tuple[IVariation, float]]: список вариаций и их весов

        """
        variations: list[tuple[IVariation, float]] = []

        if variations_str := self._cli_args.get("functions"):
            for variation_record in variations_str.split(","):
                variation_name, weight = variation_record.split(":")
                variation: IVariation = self._variation_factory.create(
                    variation_name, random_value=generator.random()
                )

                variations.append((variation, float(weight)))
        elif variations_list := self._config.get("functions"):
            for variation_dict in variations_list:
                variation: IVariation = self._variation_factory.create(
                    variation_dict["name"], random_value=generator.random()
                )

                variations.append((variation, variation_dict["weight"]))
        else:
            for variation_dict in VARIATIONS_LIST:
                variation: IVariation = self._variation_factory.create(
                    variation_dict["name"], random_value=generator.random()
                )

                variations.append((variation, variation_dict["weight"]))

        return variations

    def create_affines(self, generator: Generator) -> list[Affine]:
        """Создает список афинных преобразований из аргументов.

        Returns:
            list[Affine]: список афинных преобразований

        Raises:
            InvalidAffineParamsError: неккоретный формат афинных преобразований

        """
        affines: list[Affine] = []

        if affines_str := self._cli_args.get("affine_params"):
            try:
                for affine_record in affines_str.split("/"):
                    params: list[float] = [
                        float(param) for param in affine_record.split(",")
                    ]

                    if len(params) != AFFINE_PARAMS_QUANTITY:
                        msg: str = "Invalid quantity of affine params"
                        raise InvalidAffineParamsError(msg)

                    affine: Affine = Affine(
                        *params,
                        color=generator.random(),
                    )

                    affines.append(affine)
            except (TypeError, ValueError):
                raise InvalidAffineParamsError from None
        elif affines_list := self._config.get("affine_params"):
            try:
                affines: list[Affine] = [
                    Affine(**affines_dict, color=generator.random())
                    for affines_dict in affines_list
                ]
            except TypeError:
                raise InvalidAffineParamsError from None
        else:
            affines: list[Affine] = [
                Affine(**affines_dict, color=generator.random())
                for affines_dict in AFFINES_LIST
            ]

        return affines
