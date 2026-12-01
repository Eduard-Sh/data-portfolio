# Портфолио аналитика данных

Одностраничный сайт-портфолио на **Astro 7** со стилями **Tailwind CSS 4** (Vite-плагин, тема объявлена в CSS через `@theme`).

## Стек

| Слой | Технология |
| :--- | :--- |
| Фреймворк | `astro@^7.4.13` (static output) |
| Стили | `tailwindcss@^4.3.5` + `@tailwindcss/vite@^4.3.5` |
| Типизация | `tsconfig` → `astro/tsconfigs/strict` |
| Данные | локальный TS-массив `src/data/files.ts` (`projectCases`) |

`tailwind.config.js` намеренно отсутствует: в Tailwind 4 конфигурация живёт в CSS.
Токены темы (палитра `brand`, цвета `surface`/`ink`/`line`, `rounded-card`, `shadow-card`)
объявлены в `src/styles/global.css` в блоке `@theme` и превращаются в обычные утилиты.

## Структура

```text
/
├── astro.config.mjs          # vite.plugins: [tailwindcss()]
├── package.json
├── tsconfig.json
├── public/                   # favicon.svg, favicon.ico + files/ (артефакты кейса)
├── scripts/
│   └── fix-nb-alt.py         # post-processing alt-текстов в HTML-версии ноутбука
└── src/
    ├── assets/
    │   └── edward-sharipov.png # фото для карточки «Профиль» (оптимизируется astro:assets)
    ├── components/
    │   ├── Header.astro      # липкая навигация
    │   ├── Hero.astro        # первый экран, карточка «Профиль» с фото
    │   ├── DashboardEmbed.astro # iframe публичного дашборда DataLens
    │   ├── CaseCard.astro    # карточка кейса: метрики, вывод, стек (props)
    │   ├── Methodology.astro # секция «Методология и подводные камни» (якорь #methodology)
    │   ├── Artifacts.astro   # кнопки артефактов + пояснения под ними (props)
    │   ├── Skills.astro      # секция навыков
    │   └── Footer.astro      # подвал
    ├── data/
    │   └── files.ts          # кейсы и артефакты для /projects/
    ├── layouts/
    │   └── BaseLayout.astro  # html-оболочка, meta, global.css
    ├── pages/
    │   ├── index.astro       # Hero + featured-кейс + дашборд + тизер методологии
    │   ├── projects.astro    # кейс: карточка → методология → артефакты
    │   └── skills.astro      # страница навыков
    └── styles/
        └── global.css        # @import "tailwindcss" + @theme
```

`Footer` — это компонент (`src/components/Footer.astro`), а не страница: файл в `src/pages/`
стал бы отдельным маршрутом `/footer/`.

## Команды

| Команда | Действие |
| :--- | :--- |
| `npm install` | установить зависимости |
| `npm run dev` | dev-сервер на `http://localhost:4321` |
| `npm run build` | production-сборка в `./dist/` |
| `npm run preview` | локальный просмотр сборки |

## Публикация

Сайт: **https://eduard-sh.github.io/data-portfolio/** (GitHub Pages, project site — живёт в подкаталоге
`/data-portfolio/`).

- `astro.config.mjs`: `site: 'https://eduard-sh.github.io'` и `base: '/data-portfolio/'`; все внутренние
  ссылки (навигация, хлебные крошки, CTA, `/files/...`, canonical) строятся от
  `import.meta.env.BASE_URL` — он оканчивается на `/`, поэтому в разметке нет ни голых `/projects/`,
  ни двойных слэшей. Внешние ссылки (DataLens, mailto, Telegram) не трогаем.
- деплой — `.github/workflows/deploy.yml`: GitHub Actions по официальному экшену
  `withastro/action@v3` собирает проект и `actions/deploy-pages@v4` публикует `dist/` при каждом
  `push` в `main`; есть и ручной запуск через `workflow_dispatch` (вкладка Actions → Run workflow).
  У экшена явно указан `node-version: 24`: Astro 7 требует Node `>= 22.23.4` (`engines` в
  `package.json`), а дефолтный Node 20 в `withastro/action@v3` роняет сборку.
- в репозитории: **Settings → Pages → Source: GitHub Actions** (если не выбрано автоматически).
  Пока Pages не включён, job `deploy` падает на `actions/deploy-pages@v4` — после включения
  достаточно перезапустить упавший workflow (Actions → Run → Re-run all jobs), новый коммит не нужен.

Проверить сборку под GitHub Pages локально: `npm run build`, затем `npm run preview` и открыть
`http://localhost:4321/data-portfolio/` — ссылки должны начинаться с `/data-portfolio/`.

## Как работать с git

Репозиторий: ветка `main`, remote `origin` — `git@github.com:Eduard-Sh/data-portfolio.git`;
`push` в `main` запускает GitHub Actions и деплой на Pages.

- после каждой смысловой правки — `git add -A && git commit -m "краткое описание"`;
- проверить состояние — `git status --short --branch`: в чистом дереве выводится только `## main`.

## Как добавить кейс

Допишите объект в массив `projectCases` (`src/data/files.ts`) — карточка появится на `/projects/`:

```ts
{
  slug: 'new-case',
  title: 'Название кейса',
  subtitle: 'Контекст одной строкой: для кого и на каких данных.',
  badge: 'Excel',
  summary: 'Одна-две строки о задаче и результате.',
  metrics: '+12% к конверсии',
  conclusion: 'Что с этим делать бизнесу.',
  tags: ['SQL', 'Power BI'],
  artifacts: [
    { label: 'Скачать файл', kind: 'download', href: 'new-case.xlsx', note: 'XLSX · 120 КБ' },
  ],
}
```

На главной показывается одна карточка — кейс со `slug: 'ab-test-push-vs-banner'`
(`featuredCase` в `src/pages/index.astro`); чтобы вывести другой кейс, поменяйте slug там.
Там же под карточкой идёт серая строка «Следующие кейсы в работе».

## Кейсы и артефакты (`/projects/`)

Страница показывает **один кейс**: карточка → секция методологии → блок артефактов. Файлов внутри
может быть сколько угодно, они лежат в `public/files/` и отдаются как статика: `/files/<имя файла>`.
Данные — массив `projectCases` в `src/data/files.ts` (типы `ProjectCase` и `ProjectArtifact`),
карточка — `src/components/CaseCard.astro`, методология — `src/components/Methodology.astro`,
кнопки — `src/components/Artifacts.astro`. На главной после дашборда стоит компактный тизер
методологии со ссылкой на `/projects/#methodology`; якорь навешан на `section#methodology`
(`scroll-mt-24`, иначе заголовок уезжает под липкую шапку).

```ts
{
  slug: 'new-case',
  title: 'Название кейса',
  subtitle: 'Контекст одной строкой: для кого и на каких данных.',
  badge: 'Аналитика данных',
  summary: 'Одно-два предложения о задаче.',
  metrics: '+12% к конверсии · 3 гипотезы подтверждены',
  metricsAccent: '3 гипотезы подтверждены', // необязательно: этот фрагмент подсветится
  conclusion: 'Главный вывод: что с этим делать бизнесу.',
  tags: ['SQL', 'A/B-test'],
  artifacts: [
    {
      label: 'Скачать ноутбук',
      kind: 'download',
      href: 'case.ipynb',
      note: 'IPYNB · 120 КБ',
    },
    {
      label: 'Посмотреть методологию и код',
      kind: 'view',
      href: 'case.html',
      note: 'HTML · 711 КБ',
      description: 'Полный код очистки данных, проверки гипотез и расчёта мощности',
    },
    { label: 'Открыть дашборд', kind: 'link', href: 'https://datalens.yandex/...' },
  ],
}
```

| `kind` | Что рендерится |
| :--- | :--- |
| `download` | ссылка на `/files/<href>` с атрибутом `download` — файл скачивается |
| `view` | ссылка на `/files/<href>` с `target="_blank"` — HTML открывается в новой вкладке |
| `link` | внешний URL как есть, тоже в новой вкладке (`rel="noopener noreferrer"`) |

Правила оформления карточки:

- primary-кнопка только одна — первое скачивание (`download`), остальные кнопки secondary
  (`border border-line bg-white … hover:border-brand-300 hover:bg-brand-50 hover:text-brand-700`);
- `note` (формат и размер) выводится мелким текстом под кнопкой и необязателен;
- на мобильных кнопки идут в столбик на всю ширину, от `sm:` — в ряд с переносом
  (`flex-col gap-3 sm:flex-row sm:flex-wrap`);
- для `download`/`view` в `href` указывается **только имя файла**: префикс `/files/` и посегментное
  кодирование через `encodeURIComponent` делает компонент (в именах есть пробелы, скобки и
  кириллица) — вручную собирать ссылку не нужно;
- для `link` указывается полный внешний URL, он не кодируется;
- `metricsAccent` (опционально) — подстрока `metrics`, которую нужно акцентировать (удобно для
  «17 из 53 точек»): компонент находит её в строке и оборачивает в плашку
  `bg-white text-brand-700 ring-1 ring-brand-200`. `set:html` не используется, поэтому в данные
  нельзя случайно подсунуть разметку;
- `description` (опционально) — длинное пояснение «что внутри файла». Под кнопками оно рендерится
  отдельным списком (`Посмотреть методологию и код: Полный код очистки данных…`) — `note` с
  форматом и размером остаётся короткой подписью под кнопкой;
- у бейджа слева — инлайновая SVG-иконка (`aria-hidden="true"`), отдельных icon-пакетов в проекте нет;
- у каждой кнопки есть `aria-label` вида
  «Скачать ноутбук: skylenta-ab-test-push-vs-banner.ipynb, IPYNB · 316 КБ»:
  подпись + настоящее имя файла (или URL) + формат. Видимый текст остаётся началом accessible name.

### HTML-версия ноутбука

Ноутбук дополнительно отрендерен в статичный HTML — его можно открыть в браузере без Jupyter и без
установки Python: `public/files/skylenta-ab-test-push-vs-banner.html` (≈711 КБ, графики встроены как
`data:image/png`). Рендер подключён артефактом с `kind: 'view'` — кнопка «Посмотреть методологию и
код» открывает файл в новой вкладке (`target="_blank"`, без `download`). Сам `.ipynb` (316 КБ) лежит
рядом и скачивается кнопкой «Скачать ноутбук».

Перегенерировать после правок ноутбука:

```powershell
python -m nbconvert --to html `
  --HTMLExporter.language_code=ru `
  --output-dir "public/files" `
  "public/files/skylenta-ab-test-push-vs-banner.ipynb" `
  --output "skylenta-ab-test-push-vs-banner.html"
```

- `--HTMLExporter.language_code=ru` обязателен: по умолчанию nbconvert ставит `<html lang="en">`,
  а контент русскоязычный (влияет на переносы, озвучку скринридером и подсказки перевода в браузере).
- `nbconvert` нужен только на машине разработчика и не входит в зависимости сайта:
  `python -m pip install --user nbconvert`.
- Если `jupyter` не находится в PATH, вызывайте конвертер через `python -m nbconvert` — так работает
  и с user-установкой (`%APPDATA%\Python\Python3XX\site-packages`).
- Путь к артефактам кодируется в `Artifacts.astro` автоматически, поэтому править `href` нужно только
  при переименовании файла.
- nbconvert ставит картинкам заглушку `alt="No description has been provided for this image"`
  и печатает предупреждение «Alternative text is missing». Поэтому после конвертации alt-тексты
  проставляются скриптом `scripts/fix-nb-alt.py` (заглушки заменяются по порядку графиков):

  ```powershell
  python scripts/fix-nb-alt.py public/files/skylenta-ab-test-push-vs-banner.html
  ```

  Скрипт печатает, сколько заглушек было и осталось; ненулевой код возврата означает, что графиков
  больше, чем текстов в `ALT_TEXTS`, и список нужно дополнить.

  Проверка: `Select-String -LiteralPath 'public/files/skylenta-ab-test-push-vs-banner.html' -Pattern 'No description'` не должен ничего находить.
- GitHub Pages (Fastly) кэширует статику: если файл заменён под **тем же** именем, посетитель может
  получить старую версию. Поэтому обновлённые артефакты переименовываются
  (`skylenta-ab-test-push-vs-banner.*`) — новый путь обходит кэш без `?v=2`.

## Встроенный дашборд DataLens

Секция `#dashboard` на главной показывает публичный дашборд внутри страницы. За встраивание отвечает
`src/components/DashboardEmbed.astro`: он принимает `src`, `title`, `caption` и сам дописывает параметры.

| Параметр | Что делает |
| :--- | :--- |
| `_share_link=public` | открывает дашборд по публичной ссылке без авторизации (часть самого `src`) |
| `_no_controls=1` | скрывает панель управления: фильтры и кнопки |
| `_no_header=1` | скрывает шапку дашборда |

`_no_controls=1` убирает именно панель управления: интерактив внутри виджетов (легенда, клик по
точке карты) продолжает работать. Поэтому на главной сказано «фильтры работают», а сами параметры
`_no_controls` / `_no_header` в видимом тексте не упоминаются — они живут только в атрибуте `src`
у `<iframe>`.

```astro
<!-- дефолтная ссылка -->
<DashboardEmbed />

<!-- другой дашборд -->
<DashboardEmbed src="https://datalens.yandex/<id>?_share_link=public" title="Дашборд: продажи" />
```

Как устроен адаптив: обёртка `relative overflow-hidden`, внутри iframe с `absolute inset-0 size-full`.
От `sm:` пропорция 16:9 (`sm:aspect-video`), на мобильных фиксированные 480 px по высоте — иначе при
ширине 375 px дашборд сжался бы до нечитаемых ~210 px. Под дашбордом всегда есть ссылка
«Открыть в DataLens»: она же служит фолбэком, если хостинг когда-нибудь запретит встраивание
через `X-Frame-Options`.

## Оформление

- Светлая тема зафиксирована: `color-scheme: light` в `global.css`.
- Адаптивность mobile-first: `sm:` / `md:` / `lg:` (Hero: `lg:grid-cols-[1.15fr_0.85fr]`,
  карточки: `sm:grid-cols-2 lg:grid-cols-3`, подвал: `sm:grid-cols-2 lg:grid-cols-3`).
- Доступность: семантические теги, `aria-current` в навигации, `aria-hidden` у декоративных
  стрелок, видимый `focus-visible`-контур.
