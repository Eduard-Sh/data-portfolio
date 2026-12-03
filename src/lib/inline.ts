/**
 * Минимальный inline-парсер для текстов методологии.
 *
 * Поддерживает только два вида разметки: `**жирный**` и `` `код` ``.
 * HTML из данных не исполняется: компонент `InlineText.astro` создаёт
 * элементы сам. Вложенность «код внутри жирного» обрабатывается.
 */
export interface InlineToken {
	text: string;
	strong: boolean;
	code: boolean;
}

export function parseInline(input: string): InlineToken[] {
	const tokens: InlineToken[] = [];
	let buffer = '';
	let strong = false;
	let code = false;

	const flush = () => {
		if (!buffer) return;
		tokens.push({ text: buffer, strong, code });
		buffer = '';
	};

	let index = 0;
	while (index < input.length) {
		if (!code && input.startsWith('**', index)) {
			flush();
			strong = !strong;
			index += 2;
			continue;
		}

		// Код может быть внутри жирного: `**`id_client` — 588 записей**`.
		if (input[index] === '`') {
			flush();
			code = !code;
			index += 1;
			continue;
		}

		buffer += input[index];
		index += 1;
	}

	flush();
	return tokens;
}
