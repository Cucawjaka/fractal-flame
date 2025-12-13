from typing import TYPE_CHECKING

from application.factories.renderer import RendererFactory
from domain.entities.affine import Affine
from domain.entities.palette import Palette
from domain.entities.plot import Plot
from domain.interfaces.variation import IVariation
from domain.value_objects.params import Params

if TYPE_CHECKING:
    from application.interfaces.renderer import IRenderer


class ChaosGame:
    """Класс для генерации фракталов."""

    def __init__(
        self,
        renderer_factory: RendererFactory,
    ) -> None:
        self._renderer_factory: RendererFactory = renderer_factory

    def run(
        self,
        params: Params,
        palette: Palette,
        affine_array: list[Affine],
        variations: list[tuple[IVariation, float]],
    ) -> Plot:
        """Заполняет гистограмму фрактала.

        Args:
            params (Params): параметры генерации
            palette (Palette): палитра цветов
            affine_array (list[Affine]): список аффинных преобразований
            variations (list[tuple[IVariation, float]]): список вида [вариация, вес]

        Returns:
            Plot: гистограмма фрактала

        """
        renderer: IRenderer = self._renderer_factory.create(
            params.threads, palette, affine_array, variations
        )

        return renderer.render(params)
