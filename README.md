# Портфолио аналитика данных

Многостраничный сайт-портфолио на **Astro 7** со стилями **Tailwind CSS 4** (Vite-плагин, тема объявлена в CSS через `@theme`). Главная, каталог проектов, отдельная страница каждого кейса и страница навыков собираются статически.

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
├── public/
│   ├── files/                # публичные артефакты кейсов: CSV, IPYNB, HTML, TXT, XLSX
│   ├── og/                   # уникальные OG-обложки кейсов (og-cover.png — общая)
│   ├── googlef6fb006c41726e87.html # подтверждение Google Search Console
│   ├── yandex_9fc9a2b5b6850c7f.html # копия файла Яндекса для project URL
│   └── robots.txt            # справочная копия; корневой robots.txt — в user-site
├── scripts/
│   ├── prepare-artifacts.py  # sanitized-копии розничных ноутбуков/отчётов, CSV и графиков
│   ├── generate-og-cover.py  # общая и три кейсовые OG-обложки 1200×630
│   └── fix-nb-alt.py         # post-processing alt-текстов в HTML-версиях ноутбуков
└── src/
    ├── assets/
    │   ├── edward-sharipov.png # фото для карточки «Профиль»
    │   ├── stepik-activity.png # подтверждение практики на странице навыков
    │   └── projects/retail-eda/ # три PNG для галереи EDA
    ├── components/
    │   ├── Header.astro      # липкая навигация
    │   ├── Hero.astro        # первый экран, карточка «Профиль» с фото
    │   ├── DashboardEmbed.astro # iframe публичного дашборда DataLens
    │   ├── CaseCard.astro    # карточка кейса: метрики, вывод, стек (props)
    │   ├── CaseCharts.astro  # галерея графиков кейса
    │   ├── Methodology.astro # методология с блоками и якорем #methodology
    │   ├── Artifacts.astro   # группы кнопок артефактов + пояснения
    │   ├── InlineText.astro  # безопасный инлайн-формат `код` и **жирный**
    │   ├── Skills.astro      # секция навыков
    │   ├── SkillProofIcon.astro # иконка подтверждения навыка
    │   ├── Practice.astro    # блок практики
    │   ├── ThemeToggle.astro # переключатель светлой/тёмной темы
    │   └── Footer.astro      # подвал
    ├── data/
    │   ├── files.ts          # кейсы, артефакты и методологии для /projects/
    │   ├── site.ts           # имя, роль и контакты для метатегов и JSON-LD
    │   ├── ab-test-methodology.ts
    │   ├── retail-data-prep-methodology.ts
    │   ├── retail-eda-methodology.ts
    │   └── skills.ts
    ├── layouts/
    │   └── BaseLayout.astro  # html-оболочка, meta, global.css
    ├── lib/
    │   └── inline.ts         # парсер инлайн-разметки
    ├── pages/
    │   ├── index.astro       # Hero + кейсы + дашборд
    │   ├── projects/
    │   │   ├── index.astro   # каталог кейсов: featured + остальные карточки
    │   │   └── [slug].astro  # страница кейса по slug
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
| `python scripts/generate-og-cover.py` | пересобрать OG-обложки (нужен `Pillow`) |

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

## SEO, OG и JSON-LD

`BaseLayout.astro` принимает необязательные `ogImage`, `ogImageAlt` и `jsonLd`. По умолчанию
используется общая обложка `public/og-cover.png`; страницы кейсов передают
`og/<slug>.png` и структурированные данные. Обложки пересобираются скриптом:

```powershell
python -m pip install Pillow
python scripts/generate-og-cover.py
npm run build
```

JSON-LD:

- главная — `WebSite` + `ProfilePage` с `Person`;
- `/projects/` — `CollectionPage` с `ItemList`;
- страница кейса — `CreativeWork` + `BreadcrumbList`.

`@astrojs/sitemap` создаёт `sitemap-index.xml` и `sitemap-0.xml`.

Для домена `https://eduard-sh.github.io` корневой `robots.txt` лежит в отдельном
репозитории `Eduard-Sh.github.io` (ветка `main`, GitHub Pages из корня). Там же — файл
подтверждения Яндекса `yandex_9fc9a2b5b6850c7f.html`; удалять его нельзя, пока он нужен
Вебмастеру. В этом репозитории остаётся копия файла для project-URL, но для корневого
свойства используется файл в корне домена.

`public/robots.txt` этого проекта отдаётся по адресу `/data-portfolio/robots.txt` и служит
только справочной копией: поисковики читают `robots.txt` только из корня домена. Корневой
файл указывает на `https://eduard-sh.github.io/data-portfolio/sitemap-index.xml`.

`public/googlef6fb006c41726e87.html` — файл подтверждения Google Search Console для
URL-префикса `https://eduard-sh.github.io/data-portfolio/`; удалять его тоже нельзя, пока
подтверждение используется.

Для индексации в Search Console и Яндекс.Вебмастере указывайте
`https://eduard-sh.github.io/data-portfolio/sitemap-index.xml`.

## Как работать с git

Репозиторий: ветка `main`, remote `origin` — `git@github.com:Eduard-Sh/data-portfolio.git`;
`push` в `main` запускает GitHub Actions и деплой на Pages.

- после каждой смысловой правки — `git add -A && git commit -m "краткое описание"`;
- проверить состояние — `git status --short --branch`: в чистом дереве выводится только `## main`.

## Как добавить кейс

Кейсы живут в массиве `projectCases` (`src/data/files.ts`). По нему автоматически собираются
карточки на главной и в `/projects/`, а также отдельная страница `/projects/<slug>/`
(`src/pages/projects/[slug].astro`).

Минимальный объект:

```ts
{
  slug: 'new-case',
  title: 'Название кейса',
  subtitle: 'Контекст одной строкой: для кого и на каких данных.',
  badge: 'Excel',
  summary: 'Одна-две строки о задаче и результате.',
  description: 'Более длинное описание для meta description страницы кейса.',
  metrics: '+12% к конверсии',
  conclusion: 'Что с этим делать бизнесу.',
  source: 'Учебный кейс · данные синтетические',
  status: 'Учебный кейс',
  tags: ['SQL', 'Power BI'],
  artifacts: [
    {
      title: 'Файлы кейса',
      artifacts: [
        { label: 'Скачать файл', kind: 'download', href: 'new-case.xlsx', note: 'XLSX · 120 КБ' },
      ],
    },
  ],
  methodology: {
    blocks: [
      { heading: 'Задача и данные', paragraphs: ['Что считалось и на каких данных.'] },
    ],
  },
  // charts, dashboard и related — опциональны
}
```

`artifacts` — массив **групп**, а не плоский список: группа отделяет основные файлы от
доказательств и получает собственный заголовок и описание. `methodology` обязательна: без неё
секция методологии на странице кейса не отрисуется.

На главной флагманским считается кейс со `slug: 'ab-test-push-vs-banner'` (`featuredCase` в
`src/pages/index.astro`); остальные автоматически попадают в сетку ниже. В `/projects/` первый
кейс массива занимает всю ширину, остальные идут парами.

## Кейсы и артефакты

`/projects/` — каталог: флагманский кейс занимает всю ширину, остальные идут сеткой.
`/projects/<slug>/` — страница кейса. Порядок блоков: карточка → методология → графики
(если есть) → дашборд (если есть) → артефакты → связанные кейсы. Связанные кейсы ищутся по
`related[].slug`; отсутствующий slug молча пропускается, чтобы сборка не падала.

Файлы лежат в `public/files/` и отдаются как статика: `/files/<имя файла>`. Данные — массив
`projectCases` (`ProjectCase`, `ProjectArtifact`, `ProjectArtifactGroup`) в `src/data/files.ts`;
карточка — `CaseCard.astro`, методология — `Methodology.astro`, графики — `CaseCharts.astro`,
кнопки — `Artifacts.astro`. Для `download`/`view` в `href` указывается только имя файла:
префикс `/files/` и кодирование делает компонент.

Артефакты сгруппированы: у каждой группы есть `title`, `description` и собственный массив
`artifacts`. Внутри группы primary-кнопка только одна — первое скачивание (`download`),
остальные кнопки secondary.

| `kind` | Что рендерится |
| :--- | :--- |
| `download` | ссылка на `/files/<href>` с атрибутом `download` — файл скачивается |
| `view` | ссылка на `/files/<href>` с `target="_blank"` — HTML открывается в новой вкладке |
| `link` | внешний URL как есть, тоже в новой вкладке (`rel="noopener noreferrer"`) |

Правила оформления карточки:

- primary-кнопка только одна в каждой группе — первое скачивание (`download`), остальные кнопки
  secondary (`border border-line bg-white … hover:border-brand-300 hover:bg-brand-50 hover:text-brand-700`);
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

У каждого публичного `.ipynb` есть статичный HTML-рендер — его можно открыть без Jupyter и Python:

| Кейс | Ноутбук | HTML-версия |
| :--- | :--- | :--- |
| A/B-тест Push vs Баннер | `skylenta-ab-test-push-vs-banner.ipynb` | `skylenta-ab-test-push-vs-banner.html` |
| Подготовка розничных данных | `retail-data-prep.ipynb` | `retail-data-prep.html` |
| EDA розничных продаж | `retail-eda.ipynb` | `retail-eda.html` |

HTML подключён артефактом `kind: 'view'`: открывается в новой вкладке (`target="_blank"`, без
`download`). Сам `.ipynb` лежит рядом и скачивается кнопкой «Скачать ноутбук». Для розничных кейсов
обе версии генерирует `scripts/prepare-artifacts.py`.

Перегенерировать HTML для отдельного ноутбука:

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

## Генерация розничных артефактов

Оба розничных кейса собираются из исходных папок одним скриптом:

```powershell
python scripts/prepare-artifacts.py
```

Скрипт только читает исходные проекты и обновляет `public/files/`:

- sanitized-ноутбуки и их HTML-рендеры (`retail-data-prep.*`, `retail-eda.*`);
- HTML-отчёты без промптов и служебных путей;
- CSV для сверки: исходный, очищенный и очищенный с разметкой;
- таблицу меток комментариев, метрики качества, паспорт данных и проверку гипотез;
- три PNG для галереи EDA в `src/assets/projects/retail-eda/`.

Нужны Python-пакеты `nbconvert` и `markdown`; исходные папки можно переопределить:

```powershell
python scripts/prepare-artifacts.py --data-prep "<папка data-prep>" --eda "<папка eda>"
```

Скрипт печатает манифест с размерами всех `retail-*` файлов. После запуска проверьте, что
`dist/files/` содержит те же имена, и пересоберите сайт: `npm run build`.

## Встроенный дашборд DataLens

Секция `#dashboard` на главной и на странице A/B-кейса показывает публичный дашборд внутри
страницы. За встраивание отвечает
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

- Тема переключается контролом `ThemeToggle.astro`: светлая, тёмная или системная. Выбор хранится
  в `localStorage` под ключом `theme`, начальное состояние применяется inline-скриптом в `<head>`
  до отрисовки (без FOUC). Цвета обеих тем объявлены в `global.css` через `@theme` и
  `:root[data-theme='dark']`.
- Адаптивность mobile-first: `sm:` / `md:` / `lg:` (Hero: `lg:grid-cols-[1.15fr_0.85fr]`,
  карточки: `sm:grid-cols-2 lg:grid-cols-3`, подвал: `sm:grid-cols-2 lg:grid-cols-3`).
- Доступность: семантические теги, `aria-current` в навигации, `aria-hidden` у декоративных
  стрелок, видимый `focus-visible`-контур.
