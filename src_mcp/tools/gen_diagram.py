"""gen_diagram: генерация SVG/Excalidraw диаграммы."""


async def run(type: str, components: list = None) -> dict:
    """Генерирует диаграмму.

    Args:
        type: architecture / flow / sequence / er.
        components: Список компонентов [{id, label, x, y}].

    Returns:
        Словарь с SVG/Excalidraw JSON.
    """
    components = components or [
        {"id": "api", "label": "API"},
        {"id": "db", "label": "Database"},
        {"id": "client", "label": "Client"},
    ]

    if type == "architecture":
        svg = _gen_architecture_svg(components)
    elif type == "flow":
        svg = _gen_flow_svg(components)
    else:
        svg = _gen_architecture_svg(components)

    return {
        "type": type,
        "svg": svg,
        "excalidraw": _to_excalidraw(components, type),
    }


def _gen_architecture_svg(components: list) -> str:
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400" width="600" height="400">']
    parts.append('<style>.box{fill:#0a0a0a;stroke:#7ee787;stroke-width:2;}.lbl{fill:#fff;font:14px sans-serif;}.lne{stroke:#79c0ff;stroke-width:2;}</style>')

    for i, c in enumerate(components):
        x = c.get("x", 100 + i * 200)
        y = c.get("y", 150)
        parts.append(f'<rect x="{x-60}" y="{y-30}" width="120" height="60" rx="8" class="box"/>')
        parts.append(f'<text x="{x}" y="{y+5}" text-anchor="middle" class="lbl">{c["label"]}</text>')

    # Линии между компонентами
    for i in range(len(components) - 1):
        x1 = components[i].get("x", 100 + i * 200) + 60
        y1 = components[i].get("y", 150)
        x2 = components[i + 1].get("x", 100 + (i + 1) * 200) - 60
        y2 = components[i + 1].get("y", 150)
        parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="lne"/>')

    parts.append("</svg>")
    return "\n".join(parts)


def _gen_flow_svg(components: list) -> str:
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 500" width="600" height="500">']
    parts.append('<style>.box{fill:#0a0a0a;stroke:#7ee787;stroke-width:2;}.lbl{fill:#fff;font:12px sans-serif;}.arr{stroke:#79c0ff;stroke-width:2;marker-end:url(#a);}.lbls{font:11px sans-serif;fill:#fff;}</style>')
    parts.append('<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#79c0ff"/></marker></defs>')

    for i, c in enumerate(components):
        y = 50 + i * 100
        parts.append(f'<rect x="200" y="{y-30}" width="200" height="60" rx="8" class="box"/>')
        parts.append(f'<text x="300" y="{y+5}" text-anchor="middle" class="lbl">{c["label"]}</text>')

    for i in range(len(components) - 1):
        y1 = 50 + i * 100 + 30
        y2 = 50 + (i + 1) * 100 - 30
        parts.append(f'<line x1="300" y1="{y1}" x2="300" y2="{y2}" class="arr"/>')

    parts.append("</svg>")
    return "\n".join(parts)


def _to_excalidraw(components: list, type: str) -> dict:
    """Генерирует Excalidraw JSON."""
    elements = []
    for i, c in enumerate(components):
        x = c.get("x", 100 + i * 200)
        y = c.get("y", 150)
        elements.append({
            "type": "rectangle",
            "x": x - 60,
            "y": y - 30,
            "width": 120,
            "height": 60,
            "strokeColor": "#7ee787",
            "backgroundColor": "transparent",
            "label": {"text": c["label"]},
        })
    return {"type": "excalidraw", "version": 2, "source": "visual-studio", "elements": elements, "appState": {"viewBackgroundColor": "#0a0a0a"}}
