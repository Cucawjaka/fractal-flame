import pytest

from exceptions.infrastructure_errors import InvalidArgsError
from infrastructure.params_parsers.cli_parser import CustomArgsParser


def test_error(cli_parser: CustomArgsParser) -> None:
    """Проверяет наличие кастомной ошибки."""
    with pytest.raises(InvalidArgsError):
        cli_parser.error("error")
