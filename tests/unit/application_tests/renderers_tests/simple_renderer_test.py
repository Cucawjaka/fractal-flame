from typing import TYPE_CHECKING, Any

import numpy as np
from pytest_mock import MockerFixture

from application.renderers.simple_renderer import SimpleRenderer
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
    simple_params: Params,
) -> None:
    """Проверяет равенство результатов рендера с одинаковым seed."""
    renderer1: IRenderer = SimpleRenderer(palette, affine_array, variations)
    renderer2: IRenderer = SimpleRenderer(palette, affine_array, variations)

    plot1: Plot = renderer1.render(simple_params)
    plot2: Plot = renderer2.render(simple_params)

    assert np.array_equal(plot1._hits, plot2._hits)
    assert np.array_equal(plot1._colors, plot2._colors)


def test_print_log(
    mocker: MockerFixture,
    simple_renderer: SimpleRenderer,
) -> None:
    """Проверяет, что логи выводятся с заданным интервалом."""
    mock_logger: MockerFixture = mocker.patch(
        "application.renderers.simple_renderer.logger"
    )

    simple_renderer._print_log(100, 1000)
    simple_renderer._print_log(200, 1000)

    progress_logs: list[Any] = [
        call for call in mock_logger.info.call_args_list if call is not None
    ]
    assert len(progress_logs) == 1
