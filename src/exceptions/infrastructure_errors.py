from exceptions.program_error import ProgramError


class InfrastructureError(ProgramError):
    """Базовое исключение уровня инфраструктуры."""


class InvalidArgsError(InfrastructureError):
    """Исключение, возникающее при лишних или недостающих аргументах."""

    def __init__(
        self, msg: str = "Required parameter is missing", exit_code: int = 2
    ) -> None:
        super().__init__(msg, exit_code)


class FileDoesNotExistError(InfrastructureError):
    """Исключение несуществующего файла."""

    def __init__(self, msg: str = "File does not exist", exit_code: int = 2) -> None:
        super().__init__(msg, exit_code)


class PictureSavingError(InfrastructureError):
    """Ошибка при записи в файл."""

    def __init__(
        self, msg: str = "Can not write picture to file", exit_code: int = 1
    ) -> None:
        super().__init__(msg, exit_code)
