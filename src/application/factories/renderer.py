from application.interfaces.renderer import IRenderer
from application.renderers.multiprocessing_renderer import MultiprocessingRenderer
from application.renderers.simple_renderer import SimpleRenderer
from domain.entities.affine import Affine
from domain.entities.palette import Palette
from domain.interfaces.variation import IVariation


class RendererFactory:
    """Фабрика создания классов для рендера."""

    def create(
        self,
        threads: int,
        palette: Palette,
        affine_array: list[Affine],
        variations: list[tuple[IVariation, float]],
        seed: int,
    ) -> IRenderer:
        """Функция создания объекта.

        Args:
            threads (int): количество потоков
            palette (Palette): цветовая палитра
            affine_array (list[Affine]): список афинных преобразований
            variations (list[tuple[IVariation, float]]): список вида [вариация, вес]
            seed (int): сид для генерации

        """
        if threads == 1:
            return SimpleRenderer(palette, affine_array, variations, seed)
        return MultiprocessingRenderer(palette, affine_array, variations, seed)
