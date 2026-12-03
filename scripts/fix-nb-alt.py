"""Проставляет alt-тексты картинкам в HTML-версии ноутбука.

nbconvert 7 не переносит alt из ноутбука и подставляет заглушку
`alt="No description has been provided for this image"`, ограничиваясь
предупреждением «Alternative text is missing». Скрипт заменяет заглушки
по порядку: список ALT_TEXTS соответствует порядку графиков в ноутбуке
(barh по городам идёт первым, histplot сумм платежей — вторым).

Использование (из корня репозитория):

    python scripts/fix-nb-alt.py public/files/retail-eda.html
"""

import sys
from pathlib import Path

PLACEHOLDER = 'alt="No description has been provided for this image"'

# Ключ — имя HTML-файла, значение — alt-тексты в порядке появления картинок.
ALT_TEXTS: dict[str, tuple[str, ...]] = {
    'skylenta-ab-test-push-vs-banner.html': (
        'Количество торговых точек по городам',
        'Распределение сумм платежей: тестовая и контрольная группы',
    ),
    'retail-data-prep.html': (),
    'retail-eda.html': (
        'Доли выручки по товарным группам',
        'Распределение штук по сегментам и глубине скидки',
        'Выручка по месяцам и индекс к октябрю 2026',
    ),
}
DEFAULT_PATH = Path('public/files/skylenta-ab-test-push-vs-banner.html')


def main(path: Path) -> int:
    if not path.exists():
        print(f'Файл не найден: {path}')
        return 1

    texts = ALT_TEXTS.get(path.name, ())
    html = path.read_text(encoding='utf-8')
    before = html.count(PLACEHOLDER)
    for text in texts:
        html = html.replace(PLACEHOLDER, f'alt="{text}"', 1)
    path.write_text(html, encoding='utf-8')
    after = html.count(PLACEHOLDER)

    print(f'{path.name}: заглушек было {before}, осталось {after}')
    for text in texts:
        print(f'  alt="{text}": {html.count(f"alt=\"{text}\"")}')

    if after:
        print('ВНИМАНИЕ: картинок больше, чем ALT_TEXTS — дополните список.')
        return 1
    return 0


if __name__ == '__main__':
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PATH
    raise SystemExit(main(target))
