"""Готовит публичные копии артефактов двух розничных кейсов.

Скрипт читает исходные папки проектов, но никогда их не изменяет. На выходе:
  * sanitized-ноутбуки и их HTML-рендеры в `public/files/`;
  * HTML-отчёты без промптов и служебных путей;
  * CSV, паспорт данных и проверка гипотез;
  * три PNG для галереи EDA в `src/assets/projects/retail-eda/`.

Запуск из корня репозитория (нужен Python с `nbconvert` и `markdown`):

    python scripts/prepare-artifacts.py

Пути к исходным папкам можно переопределить:

    python scripts/prepare-artifacts.py \
        --data-prep "D:\\practicum_yandex\\project-sprint-03-retail" \
        --eda "D:\\practicum_yandex\\project-sprint-04-retail"
"""

from __future__ import annotations

import argparse
import base64
import html
import json
import mimetypes
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import markdown

REPO_ROOT = Path(__file__).resolve().parents[1]
PUBLIC_FILES = REPO_ROOT / 'public' / 'files'
EDA_ASSETS = REPO_ROOT / 'src' / 'assets' / 'projects' / 'retail-eda'

DEFAULT_DATA_PREP = Path(r'D:\practicum_yandex\project-sprint-03-retail')
DEFAULT_EDA = Path(r'D:\practicum_yandex\project-sprint-04-retail')

# Порядок важен: сначала длинные фразы, затем общие термины.
REPLACEMENTS: tuple[tuple[str, str], ...] = (
    (
        '# Проект 3-го спринта: очистка витрины Retail',
        '# Подготовка розничных данных: очистка и разметка',
    ),
    (
        '# EDA: структура выручки, промо и сезонность сети «Дом и полка»',
        '# EDA: структура выручки, промо и сезонность розничной сети',
    ),
    (
        '# EDA: сеть «Дом и полка», октябрь 2026 — январь 2027',
        '# EDA: розничная сеть, октябрь 2026 — январь 2027',
    ),
    ('Проект 3-го спринта', 'Подготовка розничных данных'),
    ('3-го спринта', 'предыдущего этапа'),
    ('3-м спринте', 'предыдущем этапе'),
    ('3-й спринт', 'предыдущий этап'),
    ('спринт 4', 'этап 4'),
    ('Спринт 4', 'Этап 4'),
    # Публичные файлы лежат в одной папке рядом с ноутбуком, без data/clean/analysis.
    (
        'В Colab загрузите CSV в папку `data/` перед запуском.',
        'В Colab загрузите CSV в текущую папку перед запуском.',
    ),
    ('data/retail-clean-annotated.csv', 'retail-clean-annotated.csv'),
    ('data/retail-clean.csv', 'retail-clean.csv'),
    ('data/retail-initial-ext.csv', 'retail-initial-ext.csv'),
    ('clean/retail-clean-annotated.csv', 'retail-clean-annotated.csv'),
    ('clean/retail-clean.csv', 'retail-clean.csv'),
    (r'clean\retail-clean-annotated.csv', 'retail-clean-annotated.csv'),
    (r'clean\retail-clean.csv', 'retail-clean.csv'),
    ('analysis/comments-labels.csv', 'retail-comments-labels.csv'),
    (r'analysis\comments-labels.csv', 'retail-comments-labels.csv'),
    ('analysis/quality-metrics.csv', 'retail-quality-metrics.csv'),
    (r'analysis\quality-metrics.csv', 'retail-quality-metrics.csv'),
    ("os.path.join('data', 'retail-initial-ext.csv')", "'retail-initial-ext.csv'"),
    ("os.path.join('clean', 'retail-clean-annotated.csv')", "'retail-clean-annotated.csv'"),
    ("os.path.join('analysis', 'comments-labels.csv')", "'retail-comments-labels.csv'"),
    ("os.path.join('analysis', 'quality-metrics.csv')", "'retail-quality-metrics.csv'"),
    ("OUTPUT_DIR = 'clean'", "OUTPUT_DIR = '.'"),
    ("OUTPUT_PATH = os.path.join(OUTPUT_DIR, 'retail-clean.csv')", "OUTPUT_PATH = 'retail-clean.csv'"),
    (
        'Порядок: чтение и проверка схемы → дедупликация → нормализация → сохранение в `clean/` → проверки.',
        'Порядок: чтение и проверка схемы → дедупликация → нормализация → сохранение рядом с ноутбуком → проверки.',
    ),
    (
        '2. Рабочая папка — корень проекта: рядом лежат `data/`, `clean/`, `analysis/` и `russian_trusted_root_ca_pem.crt`.',
        '2. Все опубликованные файлы кейса лежат рядом с ноутбуком; сертификат `russian_trusted_root_ca_pem.crt` опционален и нужен только для вызова GigaChat.',
    ),
    (
        '    ca_bundle_file=CA_BUNDLE_FILE,',
        '    ca_bundle_file=CA_BUNDLE_FILE if Path(CA_BUNDLE_FILE).exists() else None,',
    ),
    # Сначала полная фраза, иначе общие замены дают «розничная сеть, сеть …».
    ('Retail, сеть «Дом и Полка»', 'розничная сеть'),
    ('Retail', 'розничная сеть'),
    ('Дом и Полка', 'розничная сеть'),
    ('Дом и полка', 'розничная сеть'),
    ('project-sprint-04-retail/', ''),
    ('prompt_library/', 'материалы запросов/'),
    ('Sprint_3/', ''),
    ('в промпте они не перечислялись', 'в правилах разметки они не перечислялись'),
    ('в промпте разметки', 'в правилах разметки'),
    (r'C:\ProgramData\anaconda3\python.exe', 'Python 3.13.9'),
)


def sanitize_text(value: str) -> str:
    """Убирает внутреннюю нумерацию, имена папок и служебные пути."""

    for source, target in REPLACEMENTS:
        value = value.replace(source, target)
    # Остаточные формы слова «спринт» в любом падеже.
    value = re.sub(r'(?i)спринт(а|у|ом|е|ы|ов|ам|ами|ах)?', 'этап', value)
    return value


def sanitize_json(value: Any) -> Any:
    """Рекурсивно санитизирует все строки ноутбука, включая выводы."""

    if isinstance(value, str):
        return sanitize_text(value)
    if isinstance(value, list):
        return [sanitize_json(item) for item in value]
    if isinstance(value, dict):
        return {key: sanitize_json(item) for key, item in value.items()}
    return value


def copy_file(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)


def write_notebook(source: Path, target: Path) -> None:
    """Пишет sanitized-копию ноутбука, сохраняя структуру и выводы."""

    notebook = json.loads(source.read_text(encoding='utf-8'))
    notebook = sanitize_json(notebook)
    target.write_text(
        json.dumps(notebook, ensure_ascii=False, indent=1) + '\n',
        encoding='utf-8',
    )


def run_nbconvert(notebook: Path, output_name: str, title: str) -> Path:
    """Рендерит ноутбук в HTML, задаёт заголовок вкладки и alt-тексты графикам."""

    command = [
        sys.executable,
        '-m',
        'nbconvert',
        '--to',
        'html',
        '--HTMLExporter.language_code=ru',
        '--output-dir',
        str(PUBLIC_FILES),
        str(notebook),
        '--output',
        output_name,
    ]
    subprocess.run(command, cwd=REPO_ROOT, check=True)

    html_path = PUBLIC_FILES / f'{output_name}.html'
    rendered = html_path.read_text(encoding='utf-8')
    rendered = re.sub(
        r'<title>.*?</title>',
        f'<title>{html.escape(title)}</title>',
        rendered,
        count=1,
    )
    html_path.write_text(rendered, encoding='utf-8')

    subprocess.run(
        [sys.executable, str(REPO_ROOT / 'scripts' / 'fix-nb-alt.py'), str(html_path)],
        cwd=REPO_ROOT,
        check=False,
    )
    return html_path


def embed_images(body: str, base_dir: Path) -> str:
    """Встраивает локальные картинки в HTML как data URI."""

    def replace(match: re.Match[str]) -> str:
        prefix, source, suffix = match.groups()
        if source.startswith(('data:', 'http://', 'https://')):
            return match.group(0)
        image_path = (base_dir / source).resolve()
        if not image_path.exists():
            return match.group(0)
        mime = mimetypes.guess_type(image_path.name)[0] or 'application/octet-stream'
        payload = base64.b64encode(image_path.read_bytes()).decode('ascii')
        return f'{prefix}data:{mime};base64,{payload}{suffix}'

    return re.sub(r'(<img[^>]+src=")([^"]+)(")', replace, body)


def markdown_to_html(source: str, base_dir: Path | None = None) -> str:
    body = markdown.markdown(
        source,
        extensions=['tables', 'fenced_code', 'sane_lists'],
        output_format='html5',
    )
    if base_dir is not None:
        body = embed_images(body, base_dir)
    return body


def write_html_document(title: str, body: str, target: Path) -> None:
    """Собирает автономный HTML-документ с нейтральной типографикой."""

    document = f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<style>
  :root {{
    color-scheme: light dark;
    --bg: #f8fafc;
    --surface: #ffffff;
    --ink: #0f172a;
    --muted: #475569;
    --line: #e2e8f0;
    --accent: #4f46e5;
    --code: #eef2ff;
  }}
  @media (prefers-color-scheme: dark) {{
    :root {{
      --bg: #0f172a;
      --surface: #1e293b;
      --ink: #e2e8f0;
      --muted: #94a3b8;
      --line: #475569;
      --accent: #a5b4fc;
      --code: #312e81;
    }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: var(--bg);
    color: var(--ink);
    font: 16px/1.65 ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  }}
  main {{
    max-width: 900px;
    margin: 0 auto;
    padding: 40px 20px 64px;
    background: var(--surface);
  }}
  h1, h2, h3 {{ line-height: 1.25; letter-spacing: -0.01em; }}
  h1 {{ margin: 0 0 24px; font-size: 2rem; }}
  h2 {{ margin: 40px 0 12px; padding-top: 20px; border-top: 1px solid var(--line); font-size: 1.4rem; }}
  h3 {{ margin: 28px 0 10px; font-size: 1.1rem; }}
  p, li {{ color: var(--muted); }}
  strong {{ color: var(--ink); }}
  a {{ color: var(--accent); }}
  code {{
    padding: 0.1em 0.35em;
    border-radius: 4px;
    background: var(--code);
    color: var(--ink);
    font: 0.9em ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  }}
  pre {{
    overflow-x: auto;
    padding: 14px 16px;
    border: 1px solid var(--line);
    border-radius: 10px;
    background: var(--bg);
  }}
  pre code {{ padding: 0; background: none; }}
  table {{ width: 100%; border-collapse: collapse; margin: 16px 0; font-size: 0.92rem; }}
  th, td {{ padding: 8px 10px; border: 1px solid var(--line); text-align: left; vertical-align: top; }}
  th {{ color: var(--ink); background: var(--bg); }}
  img {{ display: block; max-width: 100%; height: auto; margin: 18px auto; border: 1px solid var(--line); border-radius: 10px; }}
  blockquote {{ margin: 16px 0; padding-left: 16px; border-left: 3px solid var(--line); color: var(--muted); }}
  hr {{ border: 0; border-top: 1px solid var(--line); }}
</style>
</head>
<body>
<main>
{body}
</main>
</body>
</html>
"""
    target.write_text(document, encoding='utf-8')


def prepare_data_prep(data_prep: Path) -> None:
    """Копирует данные, ноутбук и собирает отчёт без промптов."""

    source_notebook = data_prep / 'retail-project-clean.ipynb'
    notebook = PUBLIC_FILES / 'retail-data-prep.ipynb'
    write_notebook(source_notebook, notebook)
    run_nbconvert(notebook, 'retail-data-prep', 'Подготовка розничных данных — ноутбук')

    copy_file(data_prep / 'data' / 'retail-initial-ext.csv', PUBLIC_FILES / 'retail-initial-ext.csv')
    copy_file(data_prep / 'clean' / 'retail-clean.csv', PUBLIC_FILES / 'retail-clean.csv')
    copy_file(
        data_prep / 'clean' / 'retail-clean-annotated.csv',
        PUBLIC_FILES / 'retail-clean-annotated.csv',
    )
    copy_file(data_prep / 'analysis' / 'comments-labels.csv', PUBLIC_FILES / 'retail-comments-labels.csv')
    copy_file(data_prep / 'analysis' / 'quality-metrics.csv', PUBLIC_FILES / 'retail-quality-metrics.csv')

    log = sanitize_text((data_prep / 'log.md').read_text(encoding='utf-8'))
    start = log.index('## 2. Верификация')
    end = log.index('## Артефакты')
    report_body = log[start:end].strip()
    report_body = (
        report_body.replace('## 2. Верификация', '## Проверка результата')
        .replace('## 3. Качество данных', '## Качество данных')
        .replace('## 4. Тексты', '## Разметка комментариев')
    )
    report_md = f"""# Подготовка розничных данных: очистка, разметка и контроль качества

**Данные:** 20 500 → 20 000 строк × 13 колонок, октябрь 2026 — январь 2027.
**Разметка:** 30 уникальных текстов, 18 947 строк с комментариями, две ручные корректировки.
**Принцип:** числа считает код, модель предлагает — решение принимает человек. Пустые значения не заполняются, выбросы очищаются до пустого, а не заменяются правдоподобными.

{report_body}
"""
    write_html_document(
        'Подготовка розничных данных: отчёт',
        markdown_to_html(report_md),
        PUBLIC_FILES / 'retail-data-prep-report.html',
    )


def prepare_eda(eda: Path) -> None:
    """Копирует ноутбук, графики, отчёт и доказательные тексты."""

    source_notebook = eda / 'retail-eda.ipynb'
    notebook = PUBLIC_FILES / 'retail-eda.ipynb'
    write_notebook(source_notebook, notebook)
    run_nbconvert(notebook, 'retail-eda', 'EDA розничных продаж — ноутбук')

    chart_names = ('h1-revenue-share.png', 'h2-units-box.png', 'h3-monthly-revenue.png')
    for chart_name in chart_names:
        copy_file(eda / 'charts' / chart_name, EDA_ASSETS / chart_name)

    report = sanitize_text((eda / 'report' / 'eda-report.md').read_text(encoding='utf-8'))
    report = report.split('## 5. Приложение')[0].rstrip()
    report = re.sub(r'^\*\*Исполнитель:\*\*.*$', '', report, flags=re.MULTILINE)
    report = report.replace('\n\n\n', '\n\n')
    write_html_document(
        'EDA: структура выручки, промо и сезонность',
        markdown_to_html(report, eda / 'report'),
        PUBLIC_FILES / 'retail-eda-report.html',
    )

    for source_name, target_name in (
        ('passport.txt', 'retail-eda-passport.txt'),
        ('hypotheses-check.txt', 'retail-eda-hypotheses-check.txt'),
    ):
        text = sanitize_text((eda / 'analysis' / source_name).read_text(encoding='utf-8'))
        (PUBLIC_FILES / target_name).write_text(text, encoding='utf-8')


def print_manifest() -> None:
    print('\nПубличные артефакты:')
    for path in sorted(PUBLIC_FILES.iterdir()):
        if path.is_file() and path.name.startswith('retail-'):
            size = f'{path.stat().st_size:,}'.replace(',', ' ')
            print(f'  {path.name:42} {size:>10} B')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data-prep', type=Path, default=DEFAULT_DATA_PREP)
    parser.add_argument('--eda', type=Path, default=DEFAULT_EDA)
    args = parser.parse_args()

    for path in (args.data_prep, args.eda):
        if not path.exists():
            parser.error(f'Папка проекта не найдена: {path}')

    PUBLIC_FILES.mkdir(parents=True, exist_ok=True)
    EDA_ASSETS.mkdir(parents=True, exist_ok=True)

    prepare_data_prep(args.data_prep)
    prepare_eda(args.eda)
    print_manifest()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
