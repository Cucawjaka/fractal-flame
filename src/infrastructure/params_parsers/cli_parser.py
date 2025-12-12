import argparse

from exceptions.infrastructure_errors import InvalidArgsError


class CustomArgsParser(argparse.ArgumentParser):
    """Класс для парсинга аргументов командной строки."""

    def error(self, message: str) -> None:
        """Вызывает ошибку при неверных аргументах командной строки.

        Args:
            message (str): сообщения об ошибке

        Raises:
            InvalidArgsError: неверные аргументы

        """
        raise InvalidArgsError(msg=message)

    @classmethod
    def configure_parser(cls) -> "CustomArgsParser":
        """Устанавливает конфигурацию парсера.

        Returns:
            CustomArgsParser: настроенный парсер

        """
        parser = cls(description="Обработка аргументов.", add_help=False)
        parser.add_argument(
            "-w",
            "--width",
            type=int,
            help="Ширина итогового изображения",
        )
        parser.add_argument(
            "-h",
            "--height",
            type=int,
            help="Высота итогового изображения",
        )
        parser.add_argument(
            "--seed",
            type=int,
            help="Начальное значение генератора",
        )
        parser.add_argument(
            "-i",
            "--iteration-count",
            type=int,
            help="Количество итераций генерации",
        )
        parser.add_argument(
            "-o",
            "--output-path",
            type=str,
            help="Путь к файлу для записи",
        )
        parser.add_argument(
            "-t",
            "--threads",
            type=int,
            help="Количество потоков",
        )
        parser.add_argument(
            "-ap",
            "--affine-params",
            type=str,
            help="Конфигурация афинных преобразований",
        )
        parser.add_argument(
            "-f",
            "--functions",
            type=str,
            help="Конфигурация методов трансформации",
        )
        parser.add_argument(
            "--config",
            type=str,
            help="Путь к файлу конфигурации",
        )
        parser.add_argument(
            "-g",
            "--gamma-correction",
            help="Включает гамма-коррекцию",
            action="store_true",
        )
        parser.add_argument(
            "--gamma",
            type=float,
            help="Значение для гамма-коррекции",
        )
        parser.add_argument(
            "-s",
            "--symmetry-level",
            type=int,
            help="Количество поворотов вокруг центра",
        )
        parser.add_argument("--help", action="help")
        return parser
