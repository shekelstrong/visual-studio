"""gen_algorithmic_art: генерация p5.js кода."""


TEMPLATES = {
    "generative": '''function setup() {
  createCanvas({width}, {height});
  noLoop();
  background(20);
}
function draw() {
  for (let i = 0; i < 200; i++) {
    let x = random(width);
    let y = random(height);
    let s = random(20, 80);
    fill(random(colors));
    noStroke();
    circle(x, y, s);
  }
}
''',
    "flow-field": '''let particles = [];
function setup() {
  createCanvas({width}, {height});
  for (let i = 0; i < 500; i++) {
    particles.push({x: random(width), y: random(height)});
  }
}
function draw() {
  background(10, 20);
  for (let p of particles) {
    let angle = noise(p.x * 0.01, p.y * 0.01) * TWO_PI * 2;
    p.x += cos(angle) * 2;
    p.y += sin(angle) * 2;
    fill(colors[0]);
    circle(p.x, p.y, 3);
  }
}
''',
    "particles": '''let t = 0;
function setup() {
  createCanvas({width}, {height});
  noStroke();
}
function draw() {
  background(0, 20);
  t += 0.02;
  for (let i = 0; i < 100; i++) {
    let x = width / 2 + cos(t + i) * i * 3;
    let y = height / 2 + sin(t + i) * i * 3;
    fill(colors[i % colors.length]);
    circle(x, y, 10);
  }
}
''',
    "fractal": '''function setup() {
  createCanvas({width}, {height});
}
function draw() {
  background(0);
  sierpinski(0, height, width);
  noLoop();
}
function sierpinski(x, y, s) {
  if (s < 4) {
    fill(colors[0]);
    triangle(x, y, x + s, y, x + s / 2, y - s);
    return;
  }
  sierpinski(x, y, s / 2);
  sierpinski(x + s / 2, y, s / 2);
  sierpinski(x + s / 4, y - s / 2, s / 2);
}
''',
}


async def run(style: str, colors: list = None, width: int = 800, height: int = 600) -> dict:
    """Генерирует p5.js код.

    Args:
        style: generative / flow-field / particles / fractal.
        colors: Палитра цветов.
        width: Ширина canvas.
        height: Высота canvas.

    Returns:
        Словарь с p5.js кодом.
    """
    if not colors:
        colors = ["#7ee787", "#79c0ff", "#ff7b72"]
    colors_str = ", ".join(f'"{c}"' for c in colors)
    code = TEMPLATES[style].replace("{width}", str(width)).replace("{height}", str(height)).replace("colors", f"[{colors_str}]")

    return {
        "style": style,
        "width": width,
        "height": height,
        "colors": colors,
        "code": code,
        "instructions": [
            "1. Скопируй код",
            "2. Открой https://editor.p5js.org",
            "3. Вставь и нажми Play",
            "4. Сохрани как PNG: file → save → png",
        ],
    }
