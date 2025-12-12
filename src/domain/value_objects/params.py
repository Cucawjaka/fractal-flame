from dataclasses import dataclass
from pathlib import Path

from exceptions.domain_errors import InvalidParamsError

PNG_EXTENSION = ".png"


@dataclass(frozen=True)
class Params:
    """Класс для представления настроек приложения."""

    width: int
    height: int
    seed: int
    iteration_count: int
    output_path: str
    threads: int
    gamma: float | None
    symmetry_level: int

    def __post_init__(self) -> None:
        if self.height <= 0 or self.width <= 0:
            msg: str = "Invalid picture size"
            raise InvalidParamsError(msg)
        if self.iteration_count <= 0:
            msg: str = "Invalid iterations quantity"
            raise InvalidParamsError(msg)
        if Path(self.output_path).suffix != PNG_EXTENSION:
            msg: str = "Invalid output file extention"
            raise InvalidParamsError(msg)
        if self.threads <= 0:
            msg: str = "Invalid threads quantity"
            raise InvalidParamsError(msg)
        if self.symmetry_level < 1:
            msg: str = "Invalid symmetry level"
            raise InvalidParamsError(msg)
        if self.gamma is not None and self.gamma <= 0:
            msg: str = "Invalid gamma value"
            raise InvalidParamsError(msg)
