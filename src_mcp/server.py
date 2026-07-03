"""Visual Studio MCP Server — генерация визуального контента."""

import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from src_mcp.tools import gen_algorithmic_art, gen_diagram, gen_ascii, gen_pixel_art


app = Server("visual-studio")


@app.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="gen_algorithmic_art",
            description="Генерация p5.js скетча для обложки/иллюстрации.",
            inputSchema={
                "type": "object",
                "properties": {
                    "style": {"type": "string", "enum": ["generative", "flow-field", "particles", "fractal"]},
                    "colors": {"type": "array", "items": {"type": "string"}},
                    "width": {"type": "integer", "default": 800},
                    "height": {"type": "integer", "default": 600},
                },
                "required": ["style"],
            },
        ),
        Tool(
            name="gen_diagram",
            description="Генерация SVG/Excalidraw диаграммы (architecture, flow, sequence).",
            inputSchema={
                "type": "object",
                "properties": {
                    "type": {"type": "string", "enum": ["architecture", "flow", "sequence", "er"]},
                    "components": {"type": "array", "items": {"type": "object"}},
                },
                "required": ["type"],
            },
        ),
        Tool(
            name="gen_ascii",
            description="ASCII-арт: баннеры, диаграммы, логотипы.",
            inputSchema={
                "type": "object",
                "properties": {
                    "text": {"type": "string"},
                    "style": {"type": "string", "enum": ["banner", "block", "small"]},
                },
                "required": ["text"],
            },
        ),
        Tool(
            name="gen_pixel_art",
            description="Пиксель-арт (NES, Game Boy, PICO-8 палитры).",
            inputSchema={
                "type": "object",
                "properties": {
                    "subject": {"type": "string", "description": "Что рисуем"},
                    "palette": {"type": "string", "enum": ["nes", "gameboy", "pico-8", "grayscale"]},
                    "size": {"type": "integer", "default": 16},
                },
                "required": ["subject"],
            },
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    import json
    tools_map = {
        "gen_algorithmic_art": gen_algorithmic_art,
        "gen_diagram": gen_diagram,
        "gen_ascii": gen_ascii,
        "gen_pixel_art": gen_pixel_art,
    }
    try:
        result = await tools_map[name].run(**arguments)
        return [TextContent(type="text", text=json.dumps(result, ensure_ascii=False, indent=2))]
    except Exception as e:
        return [TextContent(type="text", text=f"Error: {type(e).__name__}: {e}")]


async def main():
    async with stdio_server() as (rs, ws):
        await app.run(rs, ws, app.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
