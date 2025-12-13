import logging
import time
from collections import defaultdict
from queue import Queue

logger = logging.getLogger(__name__)

LOG_INTERVAL_IN_SECONDS = 7.0


def render_logger(queue: Queue, iteration_count: int, threads: int) -> None:
    """Логирует процесс выполнения рендеринга.

    Args:
        queue (Queue): очередь для получения событий от воркеров
        iteration_count (int): количество итераций для генерации
        threads (int): количество потоков в программе

    """
    worker_iterations: int = iteration_count // threads

    workers_progress: dict[int, int] = defaultdict(int)
    prev_time: float = time.time()

    while True:
        if msg := queue.get():
            worker_id, iterations_done = msg

            workers_progress[worker_id] += iterations_done

            cur_time: float = time.time()

            if cur_time - prev_time >= LOG_INTERVAL_IN_SECONDS:
                current_progress: int = sum(workers_progress.values())
                percent_done: float = current_progress / iteration_count * 100

                progress_per_worker: list[str] = [
                    f"P{w_id}: {workers_progress[w_id] / worker_iterations * 100:.1f}%"
                    for w_id in sorted(workers_progress)
                ]

                logger_msg: str = (
                    f"Progress {percent_done:.1f}%: ("
                    + " ".join(progress_per_worker)
                    + ")"
                )
                logger.info(logger_msg)

                prev_time = cur_time
        else:
            logger.info("All iterations have been done")
            break
