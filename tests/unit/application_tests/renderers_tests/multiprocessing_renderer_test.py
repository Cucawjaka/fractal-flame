from typing import TYPE_CHECKING

import numpy as np

from application.renderers.multiprocessing_renderer import MultiprocessingRenderer
from domain.entities.affine import Affine
from domain.entities.palette import Palette
from domain.interfaces.variation import IVariation
from domain.value_objects.params import Params

if TYPE_CHECKING:
    from application.interfaces.renderer import IRenderer
    from domain.entities.plot import Plot


def test_render_with_same_seed(
    palette: Palette,
    affine_array: list[Affine],
    variations: list[tuple[IVariation, float]],
    multiprocessing_params: Params,
) -> None:
    """Проверяет равенство результатов рендера с одинаковым seed."""
    renderer1: IRenderer = MultiprocessingRenderer(palette, affine_array, variations)
    renderer2: IRenderer = MultiprocessingRenderer(palette, affine_array, variations)

    plot1: Plot = renderer1.render(multiprocessing_params)
    plot2: Plot = renderer2.render(multiprocessing_params)

    assert np.array_equal(plot1._hits, plot2._hits)
    assert np.array_equal(plot1._colors, plot2._colors)
