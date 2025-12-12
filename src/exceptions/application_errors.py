from exceptions.program_error import ProgramError


class ApplicationError(ProgramError):
    """Базовое исключение уровня приложения."""


class FactoryError(ApplicationError):
    """Исключение, возникающее при попытки созданя несуществующего обьекта."""

    def __init__(self, msg: str, exit_code: int = 2) -> None:
        super().__init__(msg, exit_code)
