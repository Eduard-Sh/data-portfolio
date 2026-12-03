"""Генерирует OG-обложки 1200×630: общую и по одной для каждого кейса.

Запуск из корня репозитория (нужен Pillow):

    python scripts/generate-og-cover.py

Обложки нужны только для превью ссылок в мессенджерах и соцсетях; на сборку
сайта они не влияют. Зависимость не входит в package.json: для генерации
достаточно `python -m pip install Pillow`.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parents[1]
PUBLIC_DIR = REPO_ROOT / 'public'

WIDTH = 1200
HEIGHT = 630
INK = '#0f172a'
SURFACE = '#1e293b'
BRAND = '#6366f1'
BRAND_DARK = '#312e81'
TEXT = '#f8fafc'

FONT_BOLD = 'C:/Windows/Fonts/arialbd.ttf'
FONT_REGULAR = 'C:/Windows/Fonts/arial.ttf'


@dataclass(frozen=True)
class Cover:
    """Тексты и акцентный цвет одной OG-обложки."""

    filename: str
    eyebrow: str
    title: str
    subtitle: str
    metric_label: str
    metric_value: str
    accent: str = BRAND
    accent_dark: str = BRAND_DARK


DEFAULT_COVER = Cover(
    filename='og-cover.png',
    eyebrow='ПОРТФОЛИО АНАЛИТИКА ДАННЫХ',
    title='Эдуард Шарипов',
    subtitle='A/B-тесты · подготовка данных · EDA',
    metric_label='СТЕК',
    metric_value='SQL · Python · Excel · DataLens',
)

CASE_COVERS = (
    Cover(
        filename='og/retail-data-prep.png',
        eyebrow='DATA PREPARATION',
        title='Подготовка розничных данных',
        subtitle='Очистка, разметка и контроль качества',
        metric_label='КЛЮЧЕВОЙ РЕЗУЛЬТАТ',
        metric_value='20 500 → 20 000 строк · 12/12 проверок OK',
        accent='#22d3ee',
        accent_dark='#155e75',
    ),
    Cover(
        filename='og/retail-eda.png',
        eyebrow='EXPLORATORY ANALYSIS',
        title='EDA розничных продаж',
        subtitle='Выручка, промо и сезонность',
        metric_label='КЛЮЧЕВОЙ РЕЗУЛЬТАТ',
        metric_value='H1–H3 не подтверждены · промо +4,0% по штукам',
        accent='#34d399',
        accent_dark='#065f46',
    ),
    Cover(
        filename='og/ab-test-push-vs-banner.png',
        eyebrow='A/B-ТЕСТ',
        title='Push vs Баннер',
        subtitle='Сегментация эффекта по 53 точкам',
        metric_label='КЛЮЧЕВОЙ РЕЗУЛЬТАТ',
        metric_value='17 из 53 точек · конверсия +4,27 п.п.',
        accent='#fbbf24',
        accent_dark='#78350f',
    ),
)


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def text_width(
    draw: ImageDraw.ImageDraw,
    text: str,
    text_font: ImageFont.FreeTypeFont,
) -> float:
    return draw.textlength(text, font=text_font)


def wrap_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    text_font: ImageFont.FreeTypeFont,
    max_width: int,
) -> list[str]:
    """Переносит строку по словам под ширину блока."""
    lines: list[str] = []
    current = ''
    for word in text.split():
        candidate = f'{current} {word}'.strip()
        if current and text_width(draw, candidate, text_font) > max_width:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines


def draw_cover(cover: Cover) -> None:
    image = Image.new('RGB', (WIDTH, HEIGHT), INK)
    draw = ImageDraw.Draw(image)

    # Мягкие геометрические акценты справа, чтобы обложка не была пустой.
    draw.ellipse((820, -260, 1360, 280), fill=SURFACE)
    draw.ellipse((980, 300, 1380, 700), fill=cover.accent_dark)

    for x in range(0, WIDTH, 80):
        draw.line((x, 0, x, HEIGHT), fill='#172033', width=1)
    for y in range(0, HEIGHT, 80):
        draw.line((0, y, WIDTH, y), fill='#172033', width=1)

    # Левая акцентная полоса.
    draw.rounded_rectangle((72, 84, 84, 546), radius=6, fill=cover.accent)

    draw.text(
        (124, 92),
        cover.eyebrow,
        font=font(FONT_BOLD, 22),
        fill='#a5b4fc',
    )

    # Подбираем размер так, чтобы заголовок занял не больше двух строк.
    title_lines: list[str] = []
    title_font = font(FONT_BOLD, 68)
    for size in (68, 60, 52, 46):
        title_font = font(FONT_BOLD, size)
        title_lines = wrap_text(draw, cover.title, title_font, 700)
        if len(title_lines) <= 2:
            break

    title_y = 150
    title_step = int(title_font.size * 1.08)
    for line in title_lines:
        draw.text((120, title_y), line, font=title_font, fill=TEXT)
        title_y += title_step

    draw.line((124, title_y + 8, 780, title_y + 8), fill=cover.accent, width=4)

    subtitle_font = font(FONT_REGULAR, 34)
    subtitle_y = title_y + 28
    for line in wrap_text(draw, cover.subtitle, subtitle_font, 660)[:2]:
        draw.text((124, subtitle_y), line, font=subtitle_font, fill=TEXT)
        subtitle_y += 42

    draw.text(
        (124, 458),
        cover.metric_label,
        font=font(FONT_BOLD, 16),
        fill='#a5b4fc',
    )
    metric_size = 28 if text_width(draw, cover.metric_value, font(FONT_BOLD, 28)) <= 680 else 24
    metric_font = font(FONT_BOLD, metric_size)
    draw.text((124, 484), cover.metric_value, font=metric_font, fill=TEXT)

    draw.text(
        (124, 588),
        'eduard-sh.github.io/data-portfolio',
        font=font(FONT_REGULAR, 20),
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
            fill=cover.accent,
        )

    draw.line(
        ((926, 350), (1036, 280), (1146, 310)),
        fill=TEXT,
        width=4,
        joint='curve',
    )
    for x, y in ((926, 350), (1036, 280), (1146, 310)):
        draw.ellipse((x - 6, y - 6, x + 6, y + 6), fill=TEXT)

    output = PUBLIC_DIR / cover.filename
    output.parent.mkdir(parents=True, exist_ok=True)
    image.save(output, format='PNG', optimize=True)
    print(f'{cover.filename}: {output} ({output.stat().st_size:,} B)')


def main() -> None:
    for cover in (DEFAULT_COVER, *CASE_COVERS):
        draw_cover(cover)


if __name__ == '__main__':
    main()
