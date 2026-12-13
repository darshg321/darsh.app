<script lang="ts">
	import { statusLabel, repo, type Project } from '#lib/data/projects.js';
	import { events } from '#lib/data/events.js';
	import { writeup } from '#lib/md.js';
	import type { Component } from 'svelte';

	// a project's own page: its card details up top, then the writeup (plain markdown) on a board.
	// relative image paths load from the repo; absolute ones (/img/...) load from static/.
	// figures: components the markdown can place with a line that's just {{name}}
	// ref: the commit code blocks link to, so line numbers stay right
	let { p, src, figures = {}, ref = 'HEAD' }: { p: Project; src: string; figures?: Record<string, Component>; ref?: string } = $props();

	const gh = $derived(repo(p));
	const doc = $derived(writeup(src, gh?.replace('https://github.com/', '') ?? '', ref));
	const been = $derived(events.filter((e) => p.events?.includes(e.slug) || e.projects?.includes(p.slug)));
</script>

<svelte:head>
	<title>{p.title} · Darsh Gupta</title>
	<meta name="description" content={p.tagline} />
	<meta property="og:type" content="article" />
	<meta property="og:site_name" content="Darsh Gupta" />
	<meta name="author" content="Darsh Gupta" />
	<meta property="og:title" content={p.title} />
	<meta property="og:description" content={p.tagline} />
	{#if p.page}<meta property="og:url" content="https://www.darsh.app{p.page}" />{/if}
	{#if p.og}
		<meta property="og:image" content="https://www.darsh.app{p.og}" />
		<meta property="og:image:width" content="1200" />
		<meta property="og:image:height" content="630" />
		<meta name="twitter:card" content="summary_large_image" />
		<meta name="twitter:image" content="https://www.darsh.app{p.og}" />
	{/if}
</svelte:head>

<div class="col"><a class="sky-link back" href="/projects">← projects</a></div>

<section class="hero col">
	<div class="intro">
		<h1 class="page-title">{p.title}</h1>
		<p class="on-sky tagline">{p.tagline}</p>
		<div class="cast">
			<div class="board {p.mask} facts">
				<div class="row">
					<span class="status {p.status}">{statusLabel[p.status]}</span>
					<span class="silk">{p.when}</span>
				</div>
				{#if p.stack.length}
					<div class="chips">{#each p.stack as s}<span class="chip">{s}</span>{/each}</div>
				{/if}
				{#if p.award}<p class="award silk">★ {p.award}</p>{/if}
				{#if been.length}
					<p class="silk been">{#each been as e, i}{i ? ', ' : ''}{#if e.url}<a href={e.url}>@ {e.name}</a>{:else}@ {e.name}{/if}{/each}</p>
				{/if}
				{#if p.links.length}
					<div class="links">
						{#each p.links as l}<a class="btn" href={l.url}>{l.label} ↗</a>{/each}
					</div>
				{/if}
			</div>
		</div>
	</div>
	<div class="cast cover-wrap">
		<figure class="cover" class:board={p.photo} class:white={p.photo} class:cut={!p.photo}>
			<img src={p.cover} alt={p.gallery[0]?.alt ?? ''} />
		</figure>
	</div>
</section>

<section class="read">
	<div class="cast">
		<article class="board {p.mask} writeup">
			{#if doc.empty}
				<p class="silk empty">writeup coming soon</p>
			{:else}
				{#each doc.parts as part, i}
					{#if i % 2 === 0}
						{#if part.trim()}<div class="md prose">{@html part}</div>{/if}
					{:else if figures[part]}
						{@const Fig = figures[part]}
						<Fig />
					{:else}
						<p class="todo">missing figure: {part}</p>
					{/if}
				{/each}
			{/if}
		</article>
	</div>
</section>

<style>
	/* everything lines up on the writeup's centred column */
	.col { max-width: 1040px; margin-left: auto; margin-right: auto; }
	.back { display: inline-block; margin-bottom: 18px; }

	.hero {
		display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.05fr); gap: 48px;
		align-items: center; margin-bottom: 56px;
	}
	.tagline { display: inline-block; font-size: 20px; margin-bottom: 22px; }
	.facts { padding: 28px 30px 24px; display: grid; gap: 14px; }
	.row { display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; }
	.award { color: var(--gold); }
	.yellow .award, .white .award { color: #7a5300; }
	.been a { color: inherit; text-decoration-color: var(--gold); text-underline-offset: 3px; }
	.links { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 2px; }
	.btn {
		font: 700 14px var(--mono); text-decoration: none; padding: 8px 14px; border-radius: 4px;
		background: var(--gold); color: var(--black);
	}
	.btn:hover { background: var(--yellow); }

	/* the cover sits on a white board like a print, slightly turned */
	.cover { padding: 28px; rotate: 1.5deg; }
	.cover img { width: 100%; border-radius: 3px; }
	/* a cut-out board floats on the sky by itself, no print behind it */
	.cover.cut { padding: 0; margin: 0; }
	.cover.cut img { border-radius: 0; }

	/* the writeup: one wide column, centred */
	.read { max-width: 1040px; margin: 0 auto; }
	.writeup { padding: 52px 64px 56px; font-size: 18px; line-height: 1.7; }
	.md:first-child :global(> :first-child) { margin-top: 0; }
	.md :global(h2) {
		font-size: 22px; margin-top: 44px; padding-bottom: 8px; scroll-margin-top: 24px;
		border-bottom: 1.5px dashed color-mix(in srgb, currentColor 35%, transparent);
	}
	.md :global(h3) { font-size: 18px; margin-top: 28px; scroll-margin-top: 24px; }
	.md :global(p), .md :global(li) { max-width: 78ch; }
	.md :global(img) { display: block; margin: 18px auto; max-height: 560px; border-radius: 4px; box-shadow: -4px 5px 0 rgba(0, 0, 0, 0.3); }
	.md :global(figure) { margin: 22px 0; }
	.md :global(figure img) { margin-bottom: 8px; }
	.md :global(figcaption) { text-align: center; font: 500 13px var(--mono); opacity: 0.75; }
	.md :global(blockquote) { border-left: 3px solid var(--gold); padding-left: 16px; opacity: 0.9; }
	.md :global(code) { font-size: 15px; }
	/* written before an update and no longer true: kept, but greyed out */
	.md :global(.old) { opacity: 0.4; filter: grayscale(1); }
	/* the opening line reads as a lede */
	.md:first-child :global(> p:first-child) { font-size: 21px; line-height: 1.5; font-weight: 600; max-width: 60ch; }

	/* short snippets from the repo between sentences: the code and its line numbers */
	.md :global(.code) {
		position: relative; margin: 4px 0 20px; border-radius: 10px; max-width: 78ch; overflow: hidden;
		background: #0d0f12; border: 1.5px solid color-mix(in srgb, currentColor 14%, transparent);
	}
	.md :global(.code-body) { display: grid; grid-template-columns: auto minmax(0, 1fr); }
	.md :global(.code pre) { margin: 0; padding: 10px 14px; background: none; border-radius: 0; font: 13.5px/1.6 var(--mono); overflow-x: auto; }
	.md :global(.code pre code) { font: inherit; background: none; padding: 0; }
	.md :global(.code .gutter) { overflow: visible; padding-right: 8px; text-align: right; user-select: none; color: #6e7681; }
	/* VS Code Dark+ colours */
	.md :global(.code code) { color: #d4d4d4; }
	.md :global(.hljs-keyword), .md :global(.hljs-meta) { color: #c586c0; }
	.md :global(.hljs-built_in), .md :global(.hljs-type), .md :global(.hljs-title.class_) { color: #4ec9b0; }
	.md :global(.hljs-literal) { color: #569cd6; }
	.md :global(.hljs-number) { color: #b5cea8; }
	.md :global(.hljs-string) { color: #ce9178; }
	.md :global(.hljs-comment) { color: #6a9955; font-style: italic; }
	.md :global(.hljs-title), .md :global(.hljs-title.function_) { color: #dcdcaa; }
	.md :global(.hljs-attr), .md :global(.hljs-variable), .md :global(.hljs-params), .md :global(.hljs-property) { color: #9cdcfe; }
	.md :global(.hljs-subst) { color: #d4d4d4; }
	/* placeholders: a paragraph starting with TODO */
	.writeup :global(p.todo) {
		position: relative; margin: 14px 0; padding: 12px 16px 12px 70px; border-radius: 4px;
		border: 1.5px dashed color-mix(in srgb, var(--gold) 70%, transparent);
		background: color-mix(in srgb, var(--gold) 7%, transparent);
		font: 500 14px/1.5 var(--mono); opacity: 0.85; max-width: none;
	}
	.writeup :global(p.todo::before) {
		content: 'TODO'; position: absolute; left: 14px; top: 12px;
		font: 700 11px/1.9 var(--mono); padding: 0 6px; border-radius: 3px; background: var(--gold); color: var(--black);
	}
	.empty { opacity: 0.6; text-align: center; }

	@media (max-width: 980px) {
		.hero { grid-template-columns: 1fr; gap: 36px; }
		.cover-wrap { max-width: 560px; }
	}
	@media (max-width: 640px) {
		.writeup { padding: 32px 20px 34px; font-size: 17px; }
		.md:first-child :global(> p:first-child) { font-size: 19px; }
		.facts { padding: 26px 22px 20px; }
	}
</style>
