"""gen_ascii: ASCII-арт."""


import pyfiglet


async def run(text: str, style: str = "banner") -> dict:
    """Генерирует ASCII-арт.

    Args:
        text: Текст.
        style: banner / block / small.

    Returns:
        Словарь с ASCII-артом.
    """
    if style == "banner":
        try:
            result = pyfiglet.figlet_format(text, font="slant")
        except Exception:
            result = f"=== {text.upper()} ==="
    elif style == "block":
        try:
            result = pyfiglet.figlet_format(text, font="block")
        except Exception:
            result = f"#{text.upper()}#"
    else:  # small
        try:
            result = pyfiglet.figlet_format(text, font="small")
        except Exception:
            result = text.upper()

    return {
        "text": text,
        "style": style,
        "ascii": result,
    }
