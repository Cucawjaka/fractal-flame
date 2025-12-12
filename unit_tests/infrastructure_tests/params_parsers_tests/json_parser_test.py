import pytest

from exceptions.infrastructure_errors import FileDoesNotExistError
from infrastructure.params_parsers.json_parser import JsonParser


def test_parse_args_from_invalid_file(json_parser: JsonParser) -> None:
    """Проверяет обработку некорректного файла."""
    with pytest.raises(FileDoesNotExistError):
        json_parser.parse_args("unexisted_config.json")
