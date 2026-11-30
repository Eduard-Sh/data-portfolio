export interface ProjectArtifact {
	/** Подпись кнопки. */
	label: string;
	/** Тип действия: скачать файл, открыть HTML в браузере, внешняя ссылка. */
	kind: 'download' | 'view' | 'link';
	/** Для download/view — имя файла в `public/files/`; для link — полный URL. */
	href: string;
	/** Необязательная подпись: формат и размер. */
	note?: string;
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
	tags: string[];
	artifacts: ProjectArtifact[];
}

export const projectCases: ProjectCase[] = [
	{
		slug: 'ab-test-push-vs-banner',
		title: 'A/B-тест Push vs Баннер',
		subtitle:
			'Учебный проект для ретейлера SkyLenta: анализ 45 841 клиента, сегментация по 17 городам.',
		badge: 'Аналитика данных',
		summary:
			'Оценка эффективности маркетинговых каналов: пуш-уведомления vs баннеры. Данные учебные (синтетические).',
		metrics: '+335 ₽ к среднему чеку · 32% точек с ростом · 38% значимых результатов',
		metricsAccent: '38% значимых результатов',
		conclusion:
			'Пуш-уведомления дают прирост в среднем, но эффект неоднороден по городам — масштабировать без сегментации рискованно.',
		tags: ['A/B-test', 'pandas', 'statistics', 'DataLens', 'Excel'],
		artifacts: [
			{
				label: 'Скачать ноутбук',
				kind: 'download',
				href: 'thesis-customer-segmentation.ipynb',
				note: 'IPYNB · 296 КБ',
			},
			{
				label: 'Посмотреть отчёт',
				kind: 'view',
				href: 'thesis-customer-segmentation.html',
				note: 'HTML · 674 КБ',
			},
			{
				label: 'Открыть калькулятор',
				kind: 'download',
				href: 'skylenta-roi-calculator.xlsx',
				note: 'XLSX · 277 КБ',
			},
			{
				label: 'Сводный отчёт',
				kind: 'download',
				href: 'ab-test-push-vs-banner-report.xlsx',
				note: 'XLSX · 11,3 КБ',
			},
		],
	},
];

