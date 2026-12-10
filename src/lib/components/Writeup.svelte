<script lang="ts">
	import { statusLabel, repo, type Project } from '#lib/data/projects.js';
	import { events } from '#lib/data/events.js';
	import { writeup } from '#lib/md.js';

	// a project's own page: its card details up top, then the writeup (plain markdown) on a board.
	// relative image paths load from the repo; absolute ones (/img/...) load from static/.
	let { p, src }: { p: Project; src: string } = $props();

	const gh = $derived(repo(p));
	const doc = $derived(writeup(src, gh?.replace('https://github.com/', '') ?? ''));
	const been = $derived(events.filter((e) => p.events?.includes(e.slug) || e.projects?.includes(p.slug)));
</script>

<svelte:head>
	<title>{p.title} · darsh.app</title>
	<meta name="description" content={p.tagline} />
</svelte:head>

<a class="sky-link back" href="/projects">← projects</a>

<section class="hero">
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
		<figure class="board white cover">
			<img src={p.cover} alt={p.gallery[0]?.alt ?? ''} />
			{#if p.coverCredit}
				<figcaption class="silk"><a href={p.coverCredit.url}>{p.coverCredit.text}</a></figcaption>
			{/if}
		</figure>
	</div>
</section>

<section class="read" class:has-toc={doc.toc.length > 1}>
	{#if doc.toc.length > 1}
		<nav class="toc" aria-label="contents">
			<p class="silk">contents</p>
			<ol>{#each doc.toc as h}<li><a href="#{h.id}">{h.text}</a></li>{/each}</ol>
		</nav>
	{/if}
	<div class="cast">
		<article class="board {p.mask} writeup prose">
			{#if doc.html.trim()}
				{@html doc.html}
			{:else}
				<p class="silk empty">writeup coming soon</p>
			{/if}
		</article>
	</div>
</section>

<style>
	.back { display: inline-block; margin-bottom: 18px; }

	.hero {
		display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.05fr); gap: 48px;
		align-items: center; margin-bottom: 64px;
	}
	.tagline { display: inline-block; font-size: 20px; margin-bottom: 22px; }
	.facts { padding: 28px 30px 24px; display: grid; gap: 14px; }
	.row { display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; }
	.award { color: var(--gold); }
	.yellow .award, .white .award { color: #7a5300; }
	.been a, .cover a { color: inherit; text-decoration-color: var(--gold); text-underline-offset: 3px; }
	.links { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 2px; }
	.btn {
		font: 700 14px var(--mono); text-decoration: none; padding: 8px 14px; border-radius: 4px;
		background: var(--gold); color: var(--black);
	}
	.btn:hover { background: var(--yellow); }

	/* the cover sits on a white board like a print, slightly turned */
	.cover { padding: 30px 28px 16px; rotate: 1.5deg; }
	.cover img { width: 100%; border-radius: 3px; }
	.cover figcaption { display: block; margin-top: 10px; text-align: center; opacity: 0.75; }

	/* the writeup: one readable column, contents on the left on wide screens */
	.read { display: grid; grid-template-columns: minmax(0, 860px); justify-content: center; gap: 32px; align-items: start; }
	.read.has-toc { grid-template-columns: 200px minmax(0, 860px); }
	.toc {
		position: sticky; top: 24px; color: #fff; text-shadow: var(--sky-text);
		background: rgba(10, 32, 64, 0.35); padding: 14px 16px; border-radius: 4px;
	}
	.toc p { margin-bottom: 8px; opacity: 0.8; }
	.toc ol { list-style: none; display: grid; gap: 6px; font: 600 14px/1.3 var(--mono); }
	.toc a { text-decoration: none; }
	.toc a:hover { text-decoration: underline; text-decoration-color: var(--yellow); text-decoration-thickness: 2px; }

	.writeup { padding: 44px 52px 48px; font-size: 18px; line-height: 1.7; }
	.writeup :global(> :first-child) { margin-top: 0; }
	.writeup :global(h2) {
		font-size: 22px; margin-top: 40px; padding-bottom: 8px; scroll-margin-top: 24px;
		border-bottom: 1.5px dashed color-mix(in srgb, currentColor 35%, transparent);
	}
	.writeup :global(h3) { font-size: 18px; margin-top: 28px; scroll-margin-top: 24px; }
	.writeup :global(p), .writeup :global(li) { max-width: 70ch; }
	.writeup :global(img) { display: block; margin: 18px auto; max-height: 560px; border-radius: 4px; box-shadow: -4px 5px 0 rgba(0, 0, 0, 0.3); }
	.writeup :global(figure) { margin: 22px 0; }
	.writeup :global(figure img) { margin-bottom: 8px; }
	.writeup :global(figcaption) { text-align: center; font: 500 13px var(--mono); opacity: 0.75; }
	.writeup :global(blockquote) { border-left: 3px solid var(--gold); padding-left: 16px; opacity: 0.9; }
	.writeup :global(code) { font-size: 15px; }
	.empty { opacity: 0.6; text-align: center; }

	@media (max-width: 980px) {
		.hero { grid-template-columns: 1fr; gap: 36px; }
		.cover-wrap { max-width: 560px; }
		.read.has-toc { grid-template-columns: minmax(0, 1fr); }
		.toc { position: static; }
	}
	@media (max-width: 640px) {
		.writeup { padding: 32px 24px 34px; font-size: 17px; }
		.facts { padding: 26px 22px 20px; }
	}
</style>
