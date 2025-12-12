import colorsys


class Palette:
    """Класс для работы с палитрой цветов."""

    def get_rgb(self, c: float) -> tuple[int, int, int]:
        """Переводит коэффициент c в систему RGB.

        Args:
            c (float): индекс цвета (0 <= c <= 1)

        Returns:
            tuple[int, int, int]: значения r, g, b

        """
        r, g, b = colorsys.hsv_to_rgb(c, 1.0, 1.0)

        return int(r * 255), int(g * 255), int(b * 255)
