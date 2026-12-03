/** Общие данные о человеке и сайте: используются в метатегах и JSON-LD. */
export const siteName = 'Эдуард Шарипов — аналитик данных';

export const person = {
	name: 'Эдуард Шарипов',
	jobTitle: 'Аналитик данных',
	email: 'ptg2@mail.ru',
	telegram: 'https://t.me/Eduard_Rashidovich',
	description:
		'Аналитик данных: продуктовые метрики, дашборды и эксперименты. Открыт к проектам и постоянной роли.',
	knowsAbout: [
		'SQL',
		'PostgreSQL',
		'Python',
		'pandas',
		'Excel',
		'DataLens',
		'A/B-тестирование',
		'статистика',
		'EDA',
	],
} as const;
