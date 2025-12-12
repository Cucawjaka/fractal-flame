from typing import Protocol

from domain.value_objects.params import Params

WIDTH = 1920
HEIGHT = 1080
SEED = 5
ITERATION_COUNT = 2500
OUTPUT_PATH = "result.png"
THREADS = 1
GAMMA = 2.2
SYMMETRY_LEVEL = 1
AFFINES_LIST = [{"a": 0.1, "b": 0.1, "c": 0.1, "d": 0.1, "e": 0.1, "f": 0.1}]
VARIATIONS_LIST = [{"name": "spherical", "weight": 0.1}]

AFFINE_PARAMS_QUANTITY = 6


class IInputDataProducer(Protocol):
    """Класс для обработки входных данных программы."""

    def create_params(self) -> Params:
        """Создает обьект Params из аргументов cli и конфига.

        Returns:
            Params: параметры генерации

        """
        ...
