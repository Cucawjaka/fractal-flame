from collections.abc import Callable

import pytest
from pytest_benchmark.fixture import BenchmarkFixture

from application.renderers.multiprocessing_renderer import MultiprocessingRenderer
from application.renderers.simple_renderer import SimpleRenderer
from domain.entities.affine import Affine
from domain.entities.palette import Palette
from domain.entities.plot import Plot
from domain.interfaces.variation import IVariation
from domain.value_objects.params import Params


def run_render(
    renderer_cls: type,
    threads: int,
    palette: Palette,
    affines: list[Affine],
    variations: list[tuple[IVariation, float]],
    params_factory: Callable[[int], Params],
) -> Plot:
    """Запускает рендер графика."""
    renderer = renderer_cls(palette, affines, variations)
    params = params_factory(threads)
    return renderer.render(params)


@pytest.mark.benchmark(group="renderer_performance")
def test_simple_renderer(
    benchmark: BenchmarkFixture,
    benchmark_palette: Palette,
    benchmark_affine_array: list[Affine],
    benchmark_variations: list[tuple[IVariation, float]],
    benchmark_params_factory: Callable[[int], Params],
) -> None:
    """Запуск с одним потоком."""
    benchmark(
        run_render,
        SimpleRenderer,
        1,
        benchmark_palette,
        benchmark_affine_array,
        benchmark_variations,
        benchmark_params_factory,
    )


@pytest.mark.benchmark(group="renderer_performance")
@pytest.mark.parametrize("threads", [1, 2, 4, 8])
def test_multiprocessing_renderer(
    benchmark: BenchmarkFixture,
    threads: int,
    benchmark_palette: Palette,
    benchmark_affine_array: list[Affine],
    benchmark_variations: list[tuple[IVariation, float]],
    benchmark_params_factory: Callable[[int], Params],
) -> None:
    """Запуск MultiprocessingRenderer с разным количеством потоков."""
    benchmark.extra_info["threads"] = threads

    benchmark(
        run_render,
        MultiprocessingRenderer,
        threads,
        benchmark_palette,
        benchmark_affine_array,
        benchmark_variations,
        benchmark_params_factory,
    )
