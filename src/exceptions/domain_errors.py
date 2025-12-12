from exceptions.program_error import ProgramError


class DomainError(ProgramError):
    """Базовое исключение доменного уровня."""


class InvalidParamsError(DomainError):
    """Исключение, возникающее при лишних или недостающих аргументах."""

    def __init__(
        self, msg: str = "Required parameter is missing", exit_code: int = 2
    ) -> None:
        super().__init__(msg, exit_code)


class InvalidAffineParamsError(DomainError):
    """Исключение, возникающее при некорретных аргумента для афинных преобразований."""

    def __init__(self, msg: str = "Invalid affine params", exit_code: int = 2) -> None:
        super().__init__(msg, exit_code)
