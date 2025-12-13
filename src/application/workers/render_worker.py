from queue import Queue

from numpy.random import PCG64, Generator

from application.dto.worker_info import WorkerInfo
from application.interfaces.renderer import CHUNK_SIZE
from domain.entities.affine import Affine
from domain.entities.flame_func import FlameFunc
from domain.entities.palette import Palette
from domain.entities.plot import Plot
from domain.interfaces.variation import IVariation
from domain.value_objects.params import Params


def render_worker(
    worker_id: int,
    queue: Queue,
    info: WorkerInfo,
    params: Params,
    affine_array: list[Affine],
    variations: list[tuple[IVariation, float]],
    palette: Palette,
) -> None:
    """Вычисляет гистограмму.

    Args:
        worker_id (int): id процесса
        queue (Queue): очередь для отправления событий
        info (WorkerInfo): информация для запуска воркера
        params (Params): параметры генерации
        affine_array (list[Affine]): афинные преобразования
        variations (list[tuple[IVariation, float]]): применяемые вариации
        palette (Palette): палитра цветов

    """
    total_iterations: int = params.iteration_count // params.threads

    bit_generator: PCG64 = PCG64(params.seed)
    for _ in range(worker_id):
        bit_generator = bit_generator.jumped()
    generator: Generator = Generator(bit_generator)

    flame_func: FlameFunc = FlameFunc(affine_array, variations, params.symmetry_level)

    with Plot.shared_memory_context(
        info.shm_hits_name, info.shm_colors_name, params.height, params.width
    ) as plot:
        cur_x: float = info.start_x
        cur_y: float = info.start_y
        cur_c: float = info.start_c

        for _ in range(20):
            cur_x, cur_y, cur_c = flame_func.apply(cur_x, cur_y, cur_c, generator)

        iterations_done: int = 0

        while iterations_done < total_iterations:
            rest_iterations: int = total_iterations - iterations_done
            current_chunk: int = min(CHUNK_SIZE, rest_iterations)

            for _ in range(current_chunk):
                cur_x, cur_y, cur_c = flame_func.apply(cur_x, cur_y, cur_c, generator)

                plot.update(cur_x, cur_y, palette.get_rgb(cur_c))

            iterations_done += current_chunk

            queue.put((worker_id, current_chunk))
