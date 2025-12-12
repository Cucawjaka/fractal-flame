from domain.entities.variations.eyefish import EyefishVariation
from domain.entities.variations.gaussian import GaussianVariation
from domain.entities.variations.handkerchief import HandkerchiefVariation
from domain.entities.variations.julia import JuliaVariation
from domain.entities.variations.linear import LinearVariation
from domain.entities.variations.rays import RaysVariation
from domain.entities.variations.spherical import Spherical
from domain.interfaces.variation import IVariation
from exceptions.application_errors import FactoryError


class VariationFactory:
    """Фабрика создания вариаций."""

    def __init__(self) -> None:
        self._registry: dict[str, type[IVariation]] = {
            "eyefish": EyefishVariation,
            "gaussian": GaussianVariation,
            "handkerchief": HandkerchiefVariation,
            "julia": JuliaVariation,
            "rays": RaysVariation,
            "linear": LinearVariation,
            "spherical": Spherical,
        }

        self._error_msg: str = "Unsupported variation"

    def create(self, key: str, **kwargs: float) -> IVariation:
        """Функция создания объекта.

        Args:
            key (str): тип создаваемого объекта
            **kwargs (float): дополнительные аргументы

        Raises:
            FactoryError: невалидный тип создаваемого объекта

        Returns:
            IVariation: экземпляр класса вариации

        """
        if cls := self._registry.get(key):
            return cls(**kwargs)
        msg = f"{self._error_msg}: {key}"
        raise FactoryError(msg)
