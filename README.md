# visual-studio

> MCP-сервер для визуального контента: алгоритмический арт (p5.js), диаграммы (SVG/Excalidraw), ASCII-арт, пиксель-арт.

[![MIT License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org)
[![MCP](https://img.shields.io/badge/MCP-compatible-purple.svg)](https://modelcontextprotocol.io)

## 🎯 Что это

MCP-сервер с 4 инструментами для визуального контента:

- 🎨 **gen_algorithmic_art** — p5.js скетч (generative, flow-field, particles, fractal)
- 📊 **gen_diagram** — SVG / Excalidraw диаграмма (architecture, flow, sequence)
- 🔤 **gen_ascii** — ASCII-арт через pyfiglet (баннеры, логотипы)
- 🎮 **gen_pixel_art** — пиксель-арт (NES, Game Boy, PICO-8 палитры)

## 📦 Установка

```bash
git clone https://github.com/shekelstrong/visual-studio.git
cd visual-studio
pip install -r requirements.txt
pip install pyfiglet  # для gen_ascii
```

## 🛠 MCP Tools

### gen_algorithmic_art
```python
result = await gen_algorithmic_art.run("flow-field", colors=["#7ee787", "#79c0ff"], width=800, height=600)
# → {code: "function setup() {...}"} 
```

4 стиля: generative / flow-field / particles / fractal.

### gen_diagram
```python
result = await gen_diagram.run("architecture", components=[
    {"id": "api", "label": "API", "x": 150, "y": 150},
    {"id": "db", "label": "PostgreSQL", "x": 350, "y": 150},
])
# → {svg: "...", excalidraw: {...}}
```

Возвращает и SVG, и Excalidraw JSON.

### gen_ascii
```python
result = await gen_ascii.run("HELLO", "banner")
# → {ascii: "____ _    _ ... ___"}
```

3 шрифта pyfiglet: slant, block, small.

### gen_pixel_art
```python
result = await gen_pixel_art.run("knight", "pico-8", 16)
# → {colors: [...], note: "...", palettes: {...}}
```

4 палитры: NES, Game Boy, PICO-8, Grayscale.

## 📁 Структура

```
visual-studio/
├── README.md
├── LICENSE
├── SKILL.md
├── requirements.txt
├── src_mcp/
│   ├── server.py
│   └── tools/
│       ├── gen_algorithmic_art.py
│       ├── gen_diagram.py
│       ├── gen_ascii.py
│       └── gen_pixel_art.py
└── .github/workflows/ci.yml
```

## 🎨 Палитры

**PICO-8** (16 цветов, ретро-игра): `#000000`, `#1D2B53`, `#7E2553`, `#008751`, `#AB5236`, `#5F574F`, `#C2C3C7`, `#FFF1E8`, `#FF004D`, `#FFA300`, `#FFEC27`, `#00E436`, `#29ADFF`, `#83769C`, `#FF77A8`, `#FFCCAA`

**Game Boy** (4 оттенка зелёного): `#0F380F`, `#306230`, `#8BAC0F`, `#9BBC0F`

**NES** (54 цвета)

## 📄 License

MIT © Vasiliy Nedopekin (shekelstrong)
