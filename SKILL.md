---
name: visual-studio
description: Генерация визуального контента. p5.js алгоритмический арт (generative, flow-field, particles, fractal), SVG/Excalidraw диаграммы, ASCII-арт через pyfiglet, пиксель-арт с палитрами (NES, Game Boy, PICO-8).
---

# Visual Studio

MCP-сервер для визуального контента.

## Когда использовать

- Нужна обложка/иллюстрация в стиле generative art
- Нужна диаграмма архитектуры (SVG или Excalidraw)
- Хочешь ASCII-баннер для README/Telegram
- Нужен пиксель-арт для ретро-игры или иконки

## 4 tools

```
идея → gen_algorithmic_art (p5.js)
       ↓
схема → gen_diagram (SVG + Excalidraw)
       ↓
текст → gen_ascii (pyfiglet)
       ↓
пиксель → gen_pixel_art (NES/GB/PICO-8)
```

## Алгоритм

### 1. gen_algorithmic_art
4 шаблона p5.js:
- **generative** — 200 случайных кругов
- **flow-field** — noise-based движение частиц
- **particles** — концентрические круги вокруг центра
- **fractal** — рекурсивный треугольник Серпинского

Копируй код в https://editor.p5js.org → Play → Save PNG.

### 2. gen_diagram
2 формата:
- **SVG** — standalone файл, вставляй куда угодно
- **Excalidraw JSON** — копируй в https://excalidraw.com → через "Open" → JSON

3 типа: architecture (горизонтальные блоки), flow (вертикальные стрелки), sequence.

### 3. gen_ascii
pyfiglet: slant (стандарт), block (большой), small (компактный).
Копируй в README / Telegram.

### 4. gen_pixel_art
4 палитры встроены в ответ. Генерируй сам в Pixilart, или через AI (midjourney/dalle).

## Pitfalls

| Ошибка | Последствие | Как избежать |
|---|---|---|
| 4K генеративка | 100MB файл, не откроется | width=800, height=600 |
| SVG без xmlns | Не отрендерится | Включён в шаблон |
| Excalidraw JSON не загружается | Пропущен source/appState | Включены |
| ASCII-баннер в monospace | Съезжает | <pre> или code block |
| PICO-8 палитра в PNG | Конвертируй в hex корректно | Используй точные цвета выше |

## Источники

6 скиллов: anthropic-algorithmic-art, architecture-diagram, ascii-art, pixel-art, anthropic-slack-gif-creator, excalidraw.
