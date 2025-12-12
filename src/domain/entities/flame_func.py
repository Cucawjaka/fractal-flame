import math

from numpy.random import Generator

from domain.entities.affine import Affine
from domain.interfaces.variation import IVariation


class FlameFunc:
    """Класс реализующий работу функции преобразования."""

    def __init__(
        self,
        affine_array: list[Affine],
        variations: list[tuple[IVariation, float]],
        symmetry_level: int,
    ) -> None:
        self._affine_array: list[Affine] = affine_array
        self._variations: list[tuple[IVariation, float]] = variations
        self._symmetry_level: int = symmetry_level

    def apply(
        self, x: float, y: float, c: float, generator: Generator
    ) -> tuple[float, float, float]:
        """Преобразует координаты точки.

        Args:
            x (float): координата точки по x
            y (float): координата точки по y
            c (float): цвет точки
            generator (Generator): генератор случайных чисел

        Returns:
            tuple[float, float, float]: преобразованные координаты и цвет точки

        """
        affine_index: int = int(generator.integers(0, len(self._affine_array)))
        affine: Affine = self._affine_array[affine_index]

        affine_x, affine_y = affine.apply(x, y)

        new_x: float = 0.0
        new_y: float = 0.0
        for variation, weight in self._variations:
            updated_x, updated_y = variation.update(affine_x, affine_y, generator)
            new_x += weight * updated_x
            new_y += weight * updated_y

        new_c = (c + affine.color) / 2

        turn_index: int = int(generator.integers(0, self._symmetry_level))
        turn_angle: float = 2 * math.pi / self._symmetry_level * turn_index

        cos_angle: float = math.cos(turn_angle)
        sin_angle: float = math.sin(turn_angle)
        rotated_x: float = new_x * cos_angle - new_y * sin_angle
        rotated_y: float = new_y * cos_angle + new_x * sin_angle

        return rotated_x, rotated_y, new_c
