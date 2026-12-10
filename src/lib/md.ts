import { Marked } from 'marked';
import hljs from 'highlight.js/lib/core';
import python from 'highlight.js/lib/languages/python';
import verilog from 'highlight.js/lib/languages/verilog';

hljs.registerLanguage('python', python);
hljs.registerLanguage('verilog', verilog);

const plain = new Marked({ gfm: true, breaks: false });

/** short markdown from the data files */
export const md = (src: string) => plain.parse(src, { async: false }) as string;

/** a build journal: relative images live in the GitHub repo, and everything loads lazily */
export function journal(src: string, repo: string) {
	const raw = `https://raw.githubusercontent.com/${repo}/HEAD/`;
	const m = new Marked({
		gfm: true,
		breaks: true,
		walkTokens(token) {
			if ((token.type === 'image' || token.type === 'link') && !/^(https?:|mailto:|#|\/)/.test(token.href)) {
				token.href = raw + token.href.replace(/^\.\//, '');
			}
		},
		renderer: {
			image({ href, text }) {
				return `<img src="${href}" alt="${text.replace(/"/g, '&quot;')}" loading="lazy" decoding="async">`;
			},
			link({ href, tokens }) {
				return `<a href="${href}" target="_blank" rel="noreferrer">${this.parser.parseInline(tokens)}</a>`;
			}
		}
	});
	// the Blueprint export starts with an HTML comment and some journals have raw <img> tags
	return m.parse(src.replace(/<!--[\s\S]*?-->/g, ''), { async: false }) as string;
}

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

const decode = (s: string) =>
	s.replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');

const slugify = (s: string) =>
	s.toLowerCase().replace(/<[^>]+>/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

/**
 * a writeup: like a journal, but `##` headings get ids and come back as a contents list,
 * a line that's just `{{name}}` becomes a figure slot, and a paragraph starting with TODO is
 * marked as a placeholder. returns the html split around the figure slots.
 */
export function writeup(src: string, repo: string, ref = 'HEAD') {
	const toc: { id: string; text: string }[] = [];
	const used = new Set<string>();
	const raw = `https://raw.githubusercontent.com/${repo}/HEAD/`;
	const m = new Marked({
		gfm: true,
		walkTokens(token) {
			if ((token.type === 'image' || token.type === 'link') && !/^(https?:|mailto:|#|\/)/.test(token.href)) {
				token.href = raw + token.href.replace(/^\.\//, '');
			}
		},
		renderer: {
			heading({ tokens, depth, text }) {
				const inner = this.parser.parseInline(tokens);
				let id = slugify(text) || 'section';
				for (let n = 2; used.has(id); n++) id = `${slugify(text)}-${n}`;
				used.add(id);
				if (depth === 2) toc.push({ id, text: decode(inner.replace(/<[^>]+>/g, '')) });
				return `<h${depth} id="${id}">${inner}</h${depth}>`;
			},
			image({ href, text, title }) {
				const img = `<img src="${href}" alt="${text.replace(/"/g, '&quot;')}" loading="lazy" decoding="async">`;
				// ![alt](src "caption") becomes a captioned figure
				return title ? `<figure>${img}<figcaption>${title}</figcaption></figure>` : img;
			},
			// ```lang path/to/file#L10-L20 gets the file as a header linking to those lines, and real line numbers
			code({ text, lang }) {
				const [l = '', file = ''] = (lang ?? '').trim().split(/\s+/);
				const m = file.match(/^(.+?)(?:#L(\d+)(?:-L(\d+))?)?$/);
				const path = m?.[1] ?? '', from = Number(m?.[2] ?? 1);
				const body = hljs.getLanguage(l) ? hljs.highlight(text, { language: l }).value : esc(text);
				const n = text.split('\n').length;
				const gutter = Array.from({ length: n }, (_, i) => from + i).join('\n');
				const url = path && repo ? `https://github.com/${repo}/blob/${ref}/${path}${m?.[2] ? `#L${m[2]}${m[3] ? `-L${m[3]}` : ''}` : ''}` : '';
				const range = m?.[2] ? ` · L${m[2]}${m[3] ? `–${m[3]}` : ''}` : '';
				const head = path
					? `<div class="code-head"><span class="code-lang">${esc(l)}</span>${url ? `<a href="${url}" target="_blank" rel="noreferrer">${esc(path)}${range} ↗</a>` : `<span>${esc(path)}</span>`}</div>`
					: '';
				return `<div class="code">${head}<div class="code-body"><pre class="gutter" aria-hidden="true">${gutter}</pre><pre><code class="hljs language-${esc(l)}">${body}</code></pre></div></div>\n`;
			},
			paragraph({ tokens }) {
				const inner = this.parser.parseInline(tokens);
				return /^TODO\b/.test(inner) ? `<p class="todo">${inner.replace(/^TODO:?\s*/, '')}</p>\n` : `<p>${inner}</p>\n`;
			},
			link({ href, tokens }) {
				const ext = /^https?:/.test(href) ? ' target="_blank" rel="noreferrer"' : '';
				return `<a href="${href}"${ext}>${this.parser.parseInline(tokens)}</a>`;
			}
		}
	});
	const prepared = src
		.replace(/<!--[\s\S]*?-->/g, '')
		.replace(/^[ \t]*\{\{\s*([\w-]+)\s*\}\}[ \t]*$/gm, '\n<div data-fig="$1"></div>\n');
	const html = m.parse(prepared, { async: false }) as string;
	// alternating: html, figure name, html, figure name, ...
	const parts = html.split(/<div data-fig="([\w-]+)"><\/div>/);
	return { parts, toc, empty: !html.trim() };
}
