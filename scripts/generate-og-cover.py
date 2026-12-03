"""Генерирует обложку 1200×630 для Open Graph.

Запуск из корня репозитория (нужен Pillow):

    python scripts/generate-og-cover.py

Файл нужен только для превью ссылок в мессенджерах и соцсетях; на сборку
сайта не влияет.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parents[1]
OUTPUT = REPO_ROOT / 'public' / 'og-cover.png'

WIDTH = 1200
HEIGHT = 630
INK = '#0f172a'
SURFACE = '#1e293b'
BRAND = '#6366f1'
BRAND_DARK = '#312e81'
TEXT = '#f8fafc'
MUTED = '#cbd5e1'

FONT_BOLD = 'C:/Windows/Fonts/arialbd.ttf'
FONT_REGULAR = 'C:/Windows/Fonts/arial.ttf'


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def main() -> None:
    image = Image.new('RGB', (WIDTH, HEIGHT), INK)
    draw = ImageDraw.Draw(image)

    # Мягкие геометрические акценты справа, чтобы обложка не была пустой.
    draw.ellipse((820, -260, 1360, 280), fill=SURFACE)
    draw.ellipse((980, 300, 1380, 700), fill=BRAND_DARK)

    for x in range(0, WIDTH, 80):
        draw.line((x, 0, x, HEIGHT), fill='#172033', width=1)
    for y in range(0, HEIGHT, 80):
        draw.line((0, y, WIDTH, y), fill='#172033', width=1)

    # Левая акцентная полоса.
    draw.rounded_rectangle((72, 84, 84, 546), radius=6, fill=BRAND)

    draw.text(
        (124, 92),
        'ПОРТФОЛИО АНАЛИТИКА ДАННЫХ',
        font=font(FONT_BOLD, 22),
        fill='#a5b4fc',
    )

    draw.text(
        (120, 150),
        'Эдуард Шарипов',
        font=font(FONT_BOLD, 78),
        fill=TEXT,
    )

    draw.line((124, 270, 770, 270), fill=BRAND, width=4)

    draw.text(
        (124, 300),
        'A/B-тесты · подготовка данных · EDA',
        font=font(FONT_REGULAR, 38),
        fill=TEXT,
    )

    draw.text(
        (124, 380),
        'SQL · Python · Excel · DataLens',
        font=font(FONT_REGULAR, 28),
        fill=MUTED,
    )

    draw.text(
        (124, 520),
        'eduard-sh.github.io/data-portfolio',
        font=font(FONT_REGULAR, 22),
        fill='#a5b4fc',
    )

    # Небольшая диаграмма справа: три бара и линия тренда.
    base_y = 500
    bars = ((900, 150), (1010, 220), (1120, 190))
    for x, height in bars:
        top = base_y - height
        draw.rounded_rectangle(
            (x, top, x + 52, base_y),
            radius=8,
            fill=BRAND if height < 200 else '#818cf8',
        )

    draw.line(
        ((926, 350), (1036, 280), (1146, 310)),
        fill=TEXT,
        width=4,
        joint='curve',
    )
    for x, y in ((926, 350), (1036, 280), (1146, 310)):
        draw.ellipse((x - 6, y - 6, x + 6, y + 6), fill=TEXT)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    image.save(OUTPUT, format='PNG', optimize=True)
    print(f'og-cover: {OUTPUT} ({OUTPUT.stat().st_size:,} B)')


if __name__ == '__main__':
    main()
