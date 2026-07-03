"""gen_pixel_art: пиксель-арт."""

# Палитры (NES, Game Boy, PICO-8)
PALETTES = {
    "nes": ["#7C7C7C", "#0000FC", "#0000BC", "#4428BC", "#940084", "#A80020", "#A81000", "#881400", "#503000", "#007800", "#006800", "#005800", "#004058", "#000000"],
    "gameboy": ["#0F380F", "#306230", "#8BAC0F", "#9BBC0F"],
    "pico-8": ["#000000", "#1D2B53", "#7E2553", "#008751", "#AB5236", "#5F574F", "#C2C3C7", "#FFF1E8", "#FF004D", "#FFA300", "#FFEC27", "#00E436", "#29ADFF", "#83769C", "#FF77A8", "#FFCCAA"],
    "grayscale": ["#000000", "#444444", "#888888", "#CCCCCC", "#FFFFFF"],
}


async def run(subject: str, palette: str = "pico-8", size: int = 16) -> dict:
    """Генерирует пиксель-арт (заглушка).

    Args:
        subject: Что рисуем.
        palette: Палитра.
        size: Размер (16x16, 32x32).

    Returns:
        Словарь с инструкцией (генерация через AI/алгоритм).
    """
    colors = PALETTES.get(palette, PALETTES["pico-8"])

    return {
        "subject": subject,
        "palette": palette,
        "size": f"{size}x{size}",
        "colors": colors,
        "note": f"Сгенерируй {size}x{size} пиксель-арт с subject='{subject}' используя палитру {palette}. Можно через AI (midjourney/dalle) или вручную в https://www.pixilart.com/. Сохрани как PNG.",
        "palettes": PALETTES,
    }
