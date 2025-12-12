from dataclasses import dataclass


@dataclass(frozen=True)
class WorkerInfo:
    """DTO для передачи информации в функцию, генерирующую фрактал."""

    shm_hits_name: str
    shm_colors_name: str
    start_x: float
    start_y: float
    start_c: float
