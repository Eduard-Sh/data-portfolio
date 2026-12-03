// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import tailwindcss from '@tailwindcss/vite';

// https://astro.build/config
export default defineConfig({
	/**
	 * Публикация на GitHub Pages как project site:
	 * https://eduard-sh.github.io/data-portfolio/
	 * `base` используется во всех внутренних ссылках через `import.meta.env.BASE_URL`.
	 */
	site: 'https://eduard-sh.github.io',
	base: '/data-portfolio/',
	integrations: [sitemap()],
	vite: {
		plugins: [tailwindcss()],
	},
});

