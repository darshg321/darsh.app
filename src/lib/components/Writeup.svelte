<script lang="ts">
	import { journal } from '#lib/md.js';

	// a writeup is one markdown file: a small `key: value` front matter block, then the body.
	// relative image paths load from the repo; absolute ones (/img/w/<slug>/...) load from static/.
	let { src, mask = 'black' }: { src: string; mask?: string } = $props();

	const parsed = $derived.by(() => {
		const m = src.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?/);
		const meta: Record<string, string> = {};
		for (const line of (m?.[1] ?? '').split(/\r?\n/)) {
			const i = line.indexOf(':');
			if (i > 0) meta[line.slice(0, i).trim()] = line.slice(i + 1).trim();
		}
		return { meta, body: m ? src.slice(m[0].length) : src };
	});
	const meta = $derived(parsed.meta);
	const html = $derived(journal(parsed.body, meta.repo ?? ''));
</script>

<svelte:head>
	<title>{meta.title ?? 'writeup'} · darsh.app</title>
	{#if meta.tagline}<meta name="description" content={meta.tagline} />{/if}
</svelte:head>

<header class="head">
	<h1 class="page-title">{meta.title}</h1>
	{#if meta.tagline || meta.date || meta.repo}
		<p class="on-sky sub">
			{#if meta.tagline}<span>{meta.tagline}</span>{/if}
			{#if meta.date}<span class="silk">{meta.date}</span>{/if}
			{#if meta.repo}<a href="https://github.com/{meta.repo}">github</a>{/if}
		</p>
	{/if}
</header>

<div class="cast">
	<article class="board {mask} writeup prose">
		{@html html}
	</article>
</div>

<style>
	.head { margin-bottom: 28px; }
	.sub { display: inline-flex; flex-wrap: wrap; align-items: baseline; gap: 6px 18px; }
	.writeup { max-width: 820px; padding: 34px 40px 36px; min-height: 160px; }
	.writeup :global(> :first-child) { margin-top: 0; }
	@media (max-width: 640px) {
		.writeup { padding: 28px 22px; }
	}
</style>
