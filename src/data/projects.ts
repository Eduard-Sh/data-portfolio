export interface Project {
	slug: string;
	title: string;
	summary: string;
	period: string;
	/** Главная цифра кейса, выводится крупно в карточке. */
	metric: string;
	/** Подпись к главной цифре. */
	metricLabel: string;
	tags: string[];
	/** Ссылка на разбор кейса. Пока страниц кейсов нет — поле не заполняется. */
	href?: string;
}

export const projects: Project[] = [
	{
		slug: 'churn-prediction',
		title: 'Прогноз оттока клиентов банка',
		summary:
			'Собрала витрину признаков в dbt и обучила модель градиентного бустинга: отток считается по 42 поведенческим признакам, а маркетинг каждую неделю получает список клиентов группы риска.',
		period: '2025 — 2026',
		metric: '−18%',
		metricLabel: 'оттока за два квартала',
		tags: ['Python', 'scikit-learn', 'dbt', 'PostgreSQL'],
	},
	{
		slug: 'ecommerce-dashboard',
		title: 'Дашборд продаж для e-commerce',
		summary:
			'Заменила 12 Excel-отчётов одним дашбордом в Power BI: продажи по каналам, маржинальность SKU, остатки и сроки доставки — обновление раз в час из витрин ClickHouse.',
		period: '2024 — 2025',
		metric: '12 → 1',
		metricLabel: 'отчёт стал одним дашбордом',
		tags: ['Power BI', 'ClickHouse', 'DAX', 'SQL'],
	},
	{
		slug: 'onboarding-ab-test',
		title: 'A/B-тест онбординга мобильного приложения',
		summary:
			'Спроектировала тест и посчитала эффект нового онбординга на конверсию в первый заказ: проверила однородность групп, оценила мощность теста и построила доверительные интервалы.',
		period: '2024',
		metric: '+4,2 п.п.',
		metricLabel: 'конверсия в первый заказ',
		tags: ['A/B-тесты', 'statsmodels', 'Python', 'Amplitude'],
	},
];
