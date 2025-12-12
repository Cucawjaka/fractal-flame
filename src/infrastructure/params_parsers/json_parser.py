import json
from pathlib import Path
from typing import Any

from exceptions.infrastructure_errors import FileDoesNotExistError


class JsonParser:
    """Класс для парсинга аргументов конфига."""

    def parse_args(self, str_path: str) -> dict[str, Any]:
        """Парсит аргументы из конфига.

        Args:
            str_path (str): путь к конфигу

        Returns:
            dict[str, Any]: словарь вида [параметр, значение]

        Raises:
            FileDoesNotExistError: файл с конфигом не найден

        """
        path: Path = Path(str_path)
        if not path.exists():
            raise FileDoesNotExistError
        with path.open() as file:
            return json.load(file)
