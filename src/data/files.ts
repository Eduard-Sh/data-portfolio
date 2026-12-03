import type { ImageMetadata } from 'astro';
import { abTestMethodology } from './ab-test-methodology';
import { retailDataPrepMethodology } from './retail-data-prep-methodology';
import { retailEdaMethodology } from './retail-eda-methodology';
import h1RevenueShare from '../assets/projects/retail-eda/h1-revenue-share.png';
import h2UnitsBox from '../assets/projects/retail-eda/h2-units-box.png';
import h3MonthlyRevenue from '../assets/projects/retail-eda/h3-monthly-revenue.png';

export interface ProjectArtifact {
	/** Подпись кнопки. */
	label: string;
	/** Тип действия: скачать файл, открыть HTML в браузере, внешняя ссылка. */
	kind: 'download' | 'view' | 'link';
	/** Для download/view — имя файла в `public/files/`; для link — полный URL. */
	href: string;
	/** Необязательная подпись: формат и размер. */
	note?: string;
	/**
	 * Необязательное длинное пояснение: что внутри файла. Выводится абзацем
	 * под блоком кнопок (`Artifacts.astro`), чтобы не ломать сетку кнопок.
	 */
	description?: string;
}

/** Логическая группа файлов: основные артефакты и доказательства. */
export interface ProjectArtifactGroup {
	title?: string;
	description?: string;
	artifacts: ProjectArtifact[];
}

/** Блок методологии с необязательными абзацами, списком и примечанием. */
export interface MethodologyBlock {
	heading: string;
	paragraphs?: string[];
	bullets?: string[];
	note?: string;
}

export interface Methodology {
	title?: string;
	intro?: string;
	blocks: MethodologyBlock[];
}

/** График кейса: Astro сам оптимизирует PNG и отдаёт srcset. */
export interface ProjectChart {
	src: ImageMetadata;
	alt: string;
	caption: string;
}

export interface DashboardConfig {
	title: string;
	caption: string;
}

/** Ссылка на связанный кейс: slug + короткое объяснение связи. */
export interface RelatedCase {
	slug: string;
	note: string;
}

export interface ProjectCase {
	slug: string;
	title: string;
	/** Короткий title для вкладки и поисковой выдачи; H1 и карточки используют title. */
	seoTitle?: string;
	subtitle: string;
	badge: string;
	summary: string;
	/** Более длинное описание для meta description страницы кейса. */
	description: string;
	/** Ключевые метрики одной строкой. */
	metrics: string;
	/**
	 * Необязательный фрагмент строки `metrics`, который нужно акцентировать
	 * (например, «38% значимых результатов»). Подсветку делает `CaseCard.astro`.
	 */
	metricsAccent?: string;
	/** Главный вывод кейса одной строкой. */
	conclusion: string;
	/**
	 * Источник и статус кейса: выводится в карточке и в начале блока методологии,
	 * чтобы дисклеймер стоял до аргументов, а не после них.
	 */
	source: string;
	/** Короткая строка статуса: например, «Учебный кейс · данные синтетические». */
	status: string;
	tags: string[];
	artifacts: ProjectArtifactGroup[];
	methodology: Methodology;
	charts?: ProjectChart[];
	dashboard?: DashboardConfig;
	related?: RelatedCase[];
}

export const projectCases: ProjectCase[] = [
	{
		slug: 'ab-test-push-vs-banner',
		title: 'A/B-тест Push vs Баннер: сегментация эффекта и финансовый сценарий',
		seoTitle: 'A/B-тест Push vs Баннер: эффект по точкам — Эдуард Шарипов',
		subtitle:
			'Анализ 45 841 клиента и 53 торговых точек в 17 городах: проверка гипотез, сегментация эффекта по точкам, интерактивный дашборд и финансовый калькулятор для сценарной оценки масштабирования.',
		badge: 'Аналитика данных',
		summary: 'Оценка эффективности маркетинговых каналов: пуш-уведомления vs баннеры.',
		description:
			'A/B-тест Push vs Баннер: методология с ограничениями, ноутбук с расчётами, финансовый калькулятор и отчёт по 53 торговым точкам.',
		metrics:
			'Ключевые результаты: конверсия +4.27 п.п. (p < 0.001) · выручка на клиента +260.60 ₽ (p < 0.001) · значимый эффект в 17 из 53 точек, убыток в 3, недостаток мощности в 33',
		metricsAccent: '17 из 53 точек',
		conclusion:
			'Пуш-уведомления дают прирост в среднем, но эффект неоднороден по городам — масштабировать без сегментации рискованно.',
		source:
			'Дипломный проект программы «Аналитик данных» (СКАЕНГ). Данные синтетические; методология, проверка гипотез и инструменты воспроизводимы на реальных данных.',
		status: 'Учебный кейс · данные синтетические',
		tags: ['A/B-test', 'pandas', 'statistics', 'DataLens', 'Excel'],
		artifacts: [
			{
				title: 'Файлы кейса',
				description:
					'Ноутбук, HTML-версия с кодом, финансовый калькулятор и сводка по торговым точкам.',
				artifacts: [
					{
						label: 'Скачать ноутбук',
						kind: 'download',
						href: 'skylenta-ab-test-push-vs-banner.ipynb',
						note: 'IPYNB · 316 КБ',
					},
					{
						label: 'Посмотреть методологию и код',
						kind: 'view',
						href: 'skylenta-ab-test-push-vs-banner.html',
						note: 'HTML · 711 КБ',
						description:
							'Полный код очистки данных, проверки гипотез и расчёта мощности — Jupyter Notebook',
					},
					{
						label: 'Открыть финансовый калькулятор (Excel)',
						kind: 'download',
						href: 'skylenta-ab-test-push-vs-banner-calculator.xlsx',
						note: 'XLSX · 278 КБ',
						description:
							'Сценарий: прирост и потери по точкам, баланс, требуемая выборка для neutral-точек',
					},
					{
						label: 'Сводный отчёт по 53 торговым точкам',
						kind: 'download',
						href: 'skylenta-ab-test-push-vs-banner-report.xlsx',
						note: 'XLSX · 26,3 КБ',
						description:
							'Листы Positive / Negative / Neutral с diff, σ, p-value и финансовым вкладом',
					},
				],
			},
		],
		methodology: abTestMethodology,
		dashboard: {
			title: 'Дашборд DataLens: A/B-тест Push vs Баннер',
			caption:
				'Публичная share-ссылка: авторизация в DataLens не нужна, дашборд открывается у любого посетителя.',
		},
	},
	{
		slug: 'retail-data-prep',
		title: 'Подготовка розничных данных: очистка, разметка и контроль качества',
		seoTitle: 'Подготовка розничных данных: очистка и разметка — Эдуард Шарипов',
		subtitle:
			'20 500 строк витрины → 20 000 очищенных наблюдений: дедупликация, нормализация, разметка 30 уникальных комментариев и 12 проверок качества.',
		badge: 'Data Preparation',
		summary:
			'Витрина розничной сети: очистка сырого CSV, разметка комментариев и контроль качества до и после.',
		description:
			'Кейс подготовки данных: очистка 20 500 строк, дедупликация, нормализация, разметка комментариев и меры качества. Ноутбук, исходный и очищенный CSV, таблица меток и отчёт опубликованы.',
		metrics:
			'20 500 → 20 000 строк · 500 дублей удалено · 12/12 проверок OK · точность данных 93,9% → 100%, консистентность месяца 97,0% → 100%',
		metricsAccent: '12/12 проверок OK',
		conclusion:
			'Очистка снижает полноту revenue с 94,1% до 91,8% — это ожидаемая плата за удаление 459 выбросов; пустые значения не заполнялись, комментарии размечены моделью, две записи исправлены вручную.',
		source:
			'Учебный кейс на синтетических данных. Ноутбук, две версии очищенного CSV, таблица меток и меры качества опубликованы.',
		status: 'Учебный кейс · данные синтетические',
		tags: ['pandas', 'Python', 'data quality', 'GigaChat', 'CSV'],
		artifacts: [
			{
				title: 'Основные файлы',
				description:
					'Ноутбук, HTML-версия с выводами, две версии очищенной витрины и метки комментариев.',
				artifacts: [
					{
						label: 'Скачать ноутбук',
						kind: 'download',
						href: 'retail-data-prep.ipynb',
						note: 'IPYNB · 79 КБ',
						description:
							'Полный код очистки, проверок, разметки и расчёта мер качества.',
					},
					{
						label: 'Посмотреть код и проверки',
						kind: 'view',
						href: 'retail-data-prep.html',
						note: 'HTML · 535 КБ',
						description:
							'Отрендеренный ноутбук: код, таблицы проверок и выводы без запуска Jupyter.',
					},
					{
						label: 'Скачать очищенную витрину',
						kind: 'download',
						href: 'retail-clean.csv',
						note: 'CSV · 3,8 МБ',
						description:
							'20 000 × 13: дубли удалены, типы приведены, выбросы очищены до пустого.',
					},
					{
						label: 'Скачать витрину с метками',
						kind: 'download',
						href: 'retail-clean-annotated.csv',
						note: 'CSV · 6,2 МБ',
						description:
							'20 000 × 16: очищенная витрина плюс тема, тональность и сводка комментария — вход для EDA.',
					},
					{
						label: 'Скачать разметку комментариев',
						kind: 'download',
						href: 'retail-comments-labels.csv',
						note: 'CSV · 6,9 КБ',
						description:
							'30 уникальных комментариев: тема, тональность, две ручные корректировки.',
					},
				],
			},
			{
				title: 'Проверка и происхождение',
				description:
					'Исходный файл, метрики качества и отчёт: можно пройти путь от сырых данных до очищенных.',
				artifacts: [
					{
						label: 'Скачать исходную витрину',
						kind: 'download',
						href: 'retail-initial-ext.csv',
						note: 'CSV · 3,8 МБ',
						description:
							'Исходные 20 500 × 13 строк — для сверки и воспроизведения очистки.',
					},
					{
						label: 'Скачать меры качества',
						kind: 'download',
						href: 'retail-quality-metrics.csv',
						note: 'CSV · 605 Б',
						description:
							'Полнота, точность и консистентность до и после очистки.',
					},
					{
						label: 'Открыть отчёт о подготовке',
						kind: 'view',
						href: 'retail-data-prep-report.html',
						note: 'HTML · 14 КБ',
						description:
							'Отчёт: проверки, меры качества и разметка комментариев.',
					},
				],
			},
		],
		methodology: retailDataPrepMethodology,
		related: [
			{
				slug: 'retail-eda',
				note:
					'Продолжение: на очищенной витрине проверяются структура выручки, промо и сезонность.',
			},
		],
	},
	{
		slug: 'retail-eda',
		title: 'EDA розничных продаж: структура выручки, промо и сезонность',
		seoTitle: 'EDA розничных продаж: выручка, промо, сезонность — Эдуард Шарипов',
		subtitle:
			'20 000 наблюдений, панель 5 000 связок «магазин × товар» × 4 месяца: три гипотезы, шесть проверок устойчивости и визуализация.',
		badge: 'Exploratory Analysis',
		summary:
			'Исследовательский анализ очищенной витрины из кейса Data Preparation: где концентрируется выручка, работает ли промо и есть ли предновогодний пик.',
		description:
			'EDA розничных продаж на очищенной витрине: проверка гипотез о концентрации выручки, эффекте промо и сезонности. Ноутбук, отчёт, паспорт данных и результаты проверки гипотез опубликованы.',
		metrics:
			'H1–H3 не подтверждены: концентрация выручки слабая (24,1%), promo +4,0% по штукам, декабрь −2,4% к октябрю',
		metricsAccent: 'H1–H3 не подтверждены',
		conclusion:
			'Выручка распределена почти равномерно; промо даёт небольшой прирост, но сегмент и скидка закреплены за SKU, поэтому причинный эффект не выделяется; предновогоднего пика в данных нет.',
		source:
			'Учебный кейс на синтетических данных. Ноутбук, отчёт, паспорт данных и проверка гипотез опубликованы.',
		status: 'Учебный кейс · данные синтетические',
		tags: ['pandas', 'Matplotlib', 'Seaborn', 'EDA', 'statistics'],
		artifacts: [
			{
				title: 'Основные файлы',
				description:
					'Ноутбук с графиками, HTML-версия и отчёт с интерпретацией гипотез.',
				artifacts: [
					{
						label: 'Скачать ноутбук',
						kind: 'download',
						href: 'retail-eda.ipynb',
						note: 'IPYNB · 323 КБ',
						description:
							'Полный код EDA: статистики, корреляции, groupby, три графика и шесть проверок устойчивости. Для запуска и воспроизведения.',
					},
					{
						label: 'Посмотреть код и графики',
						kind: 'view',
						href: 'retail-eda.html',
						note: 'HTML · 693 КБ',
						description:
							'Отрендеренный ноутбук с выводами и графиками — без запуска Jupyter.',
					},
					{
						label: 'Открыть отчёт EDA',
						kind: 'view',
						href: 'retail-eda-report.html',
						note: 'HTML · 344 КБ',
						description:
							'Структурированный отчёт: вопрос, данные, три гипотезы, инсайт и ограничения.',
					},
				],
			},
			{
				title: 'Доказательства',
				description:
					'Данные EDA, паспорт и проверка гипотез: что именно считалось и какие проверки устойчивости пройдены.',
				artifacts: [
					{
						label: 'Скачать данные EDA',
						kind: 'download',
						href: 'retail-clean-annotated.csv',
						note: 'CSV · 6,2 МБ',
						description:
							'20 000 × 16 строк, на которых посчитаны гипотезы; витрина очищена и размечена в кейсе Data Preparation.',
					},
					{
						label: 'Открыть паспорт данных',
						kind: 'view',
						href: 'retail-eda-passport.txt',
						note: 'TXT · 6,6 КБ',
						description:
							'Схема, пропуски, распределения и ограничения исходной панели.',
					},
					{
						label: 'Открыть проверку гипотез',
						kind: 'view',
						href: 'retail-eda-hypotheses-check.txt',
						note: 'TXT · 2,6 КБ',
						description:
							'Критерии H1–H3 и результаты шести проверок устойчивости.',
					},
				],
			},
		],
		methodology: retailEdaMethodology,
		charts: [
			{
				src: h1RevenueShare,
				alt: 'Доли выручки по товарным группам',
				caption:
					'H1: крупнейшая группа — «без артикула» 24,1%, разрыв со второй — 1,9 п.п.; концентрации нет.',
			},
			{
				src: h2UnitsBox,
				alt: 'Распределение штук по сегментам и глубине скидки',
				caption:
					'H2: promo +4,0% по штукам и +6,3% по выручке; 15% по средним выше 25%, по медиане — нет.',
			},
			{
				src: h3MonthlyRevenue,
				alt: 'Выручка по месяцам и индекс к октябрю 2026',
				caption:
					'H3: максимум выручки в октябре 275,4 млн ₽; декабрь −2,4% к октябрю, январь −0,2% к декабрю.',
			},
		],
		related: [
			{
				slug: 'retail-data-prep',
				note:
					'Данные — очищенная и размеченная витрина из кейса Data Preparation: 20 500 → 20 000 строк, 12/12 проверок очистки. Исходник и результат опубликованы.',
			},
		],
	},
];


