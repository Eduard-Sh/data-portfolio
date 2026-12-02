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

export interface ProjectCase {
	slug: string;
	title: string;
	subtitle: string;
	badge: string;
	summary: string;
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
	tags: string[];
	artifacts: ProjectArtifact[];
}

export const projectCases: ProjectCase[] = [
	{
		slug: 'ab-test-push-vs-banner',
		title: 'A/B-тест Push vs Баннер: сегментация эффекта и финансовый сценарий',
		subtitle:
			'Анализ 45 841 клиента и 53 торговых точек в 17 городах: проверка гипотез, сегментация эффекта по точкам, интерактивный дашборд и финансовый калькулятор для сценарной оценки масштабирования.',
		badge: 'Аналитика данных',
		summary: 'Оценка эффективности маркетинговых каналов: пуш-уведомления vs баннеры.',
		metrics:
			'Ключевые результаты: конверсия +4.27 п.п. (p < 0.001) · выручка на клиента +260.60 ₽ (p < 0.001) · значимый эффект в 17 из 53 точек, убыток в 3, недостаток мощности в 33',
		metricsAccent: '17 из 53 точек',
		conclusion:
			'Пуш-уведомления дают прирост в среднем, но эффект неоднороден по городам — масштабировать без сегментации рискованно.',
		source:
			'Дипломный проект программы «Аналитик данных» (СКАЕНГ). Данные синтетические; методология, проверка гипотез и инструменты воспроизводимы на реальных данных.',
		tags: ['A/B-test', 'pandas', 'statistics', 'DataLens', 'Excel'],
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
				description: 'Листы Positive / Negative / Neutral с diff, σ, p-value и финансовым вкладом',
			},
		],
	},
];

