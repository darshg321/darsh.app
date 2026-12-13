<script lang="ts">
	import ProjectCard from '#lib/components/ProjectCard.svelte';
	import EventCard from '#lib/components/EventCard.svelte';
	import { projects, bySlug, repo } from '#lib/data/projects.js';
	import { events, eventUrl } from '#lib/data/events.js';
	import { contact } from '#lib/data/about.js';
	import { themeFonts } from '#lib/fonts.js';
	import Seo from '#lib/components/Seo.svelte';
	import { SITE, NAME, PHOTO, sameAs, jsonLd } from '#lib/seo.js';

	const featured = ['icey', 'bing-bang-dream-adventure', 'ultisense'].map((s) => bySlug(s)!);
	const ran = events.filter((e) => e.kind === 'ran');
	const recent = [
		{ slug: 'icey', note: 'an FPGA board, a course, and now a chip', lang: 'Verilog', img: '/img/cut/icey.webp', cut: true },
		{ slug: 'dayoneof', note: 'the site and Slack bot for dayoneof', lang: 'Svelte', img: '/img/s/dayoneof.webp' },
		{ slug: 'cs-club-site', note: 'our club, its prizes, and what members build', lang: 'Svelte', img: '/img/s/cs.webp' }
	];
	const contacts = [
		{ icon: 'email', label: 'email', handle: contact.email, url: `mailto:${contact.email}`, mask: 'red' },
		...contact.links.map((l, i) => ({ icon: l.label, ...l, mask: ['green', 'white', 'blue'][i] }))
	];

	const countless = bySlug('countless')!;
	const built = projects.filter((p) => p.kind !== 'software' && p.status === 'built').length;

	// the site over ssh (term/ in this repo); clicking copies the command
	const command = 'ssh darsh.app';
	let note = $state('');
	async function copy() {
		try {
			await navigator.clipboard.writeText(command);
			note = 'copied! paste it into a terminal';
		} catch {
			note = "couldn't copy, type it into a terminal";
		}
		setTimeout(() => (note = ''), 3500);
	}

	// who this site is about, so Google can tie "Darsh Gupta" to this page and the profiles in sameAs
	const ld = jsonLd({
		'@context': 'https://schema.org',
		'@graph': [
			{
				'@type': 'WebSite',
				'@id': `${SITE}/#website`,
				url: `${SITE}/`,
				name: NAME,
				alternateName: ['darsh.app', 'darsh'],
				publisher: { '@id': `${SITE}/#me` }
			},
			{
				'@type': 'ProfilePage',
				'@id': `${SITE}/#page`,
				url: `${SITE}/`,
				name: `${NAME} · darsh.app`,
				isPartOf: { '@id': `${SITE}/#website` },
				mainEntity: { '@id': `${SITE}/#me` }
			},
			{
				'@type': 'Person',
				'@id': `${SITE}/#me`,
				name: NAME,
				alternateName: 'darsh',
				url: `${SITE}/`,
				image: SITE + PHOTO,
				description: 'Grade 12 student in Mississauga, Ontario who builds circuit boards, robots, drones and an FPGA chip.',
				address: { '@type': 'PostalAddress', addressLocality: 'Mississauga', addressRegion: 'ON', addressCountry: 'CA' },
				affiliation: { '@type': 'HighSchool', name: 'John Fraser Secondary School' },
				knowsAbout: ['PCB design', 'KiCad', 'FPGA', 'Verilog', 'robotics', 'drones', 'embedded systems'],
				sameAs
			}
		]
	});
</script>

<Seo
	title="{NAME}: circuit boards, robots and drones · darsh.app"
	description="{NAME} is a grade 12 student in Mississauga, Ontario who builds circuit boards, robots, drones and an FPGA chip, and runs FraserHacks and Dayoneof."
/>

<svelte:head>
	{@html ld}
	<link rel="stylesheet" href={themeFonts} />
</svelte:head>

<section class="about">
	<div>
		<h1 class="big">hiya!</h1>
		<p class="on-sky">
			i'm Darsh Gupta, a grade 12 student in Mississauga, Ontario, and i make hardware: circuit boards, robots, drones and
			the occasional thing that lights up.
		</p>
		<p class="on-sky">
			i started out writing software in 2022. these days it's mostly KiCad, a soldering iron and a 3D printer, and right
			now an FPGA board and a chip to go with it.
		</p>
		<p class="on-sky">
			i co-lead <a href={eventUrl('fraserhacks')}>FraserHacks</a>, run <a href={eventUrl('dayoneof')}>Dayoneof</a> with Hack Club,
			lead the <a href={eventUrl('csclub')}>CS Club</a>, and led controls on <a href="/about#frc">FRC team 1325</a>.
		</p>
	</div>
	<div class="cast term-wrap">
		<button type="button" class="term" onclick={copy} aria-label="copy the command: {command}">
			<span class="term-bar" aria-hidden="true"><i></i><i></i><i></i><span>darsh@home: ~</span></span>
			<span class="term-body">
				<span class="term-note"># try it !!</span>
				<span class="term-line"><span class="prompt">~ $</span> {command}<span class="cursor" aria-hidden="true"></span></span>
				<span class="term-out">the whole site, in your terminal</span>
			</span>
			<span class="term-hint">
				{note || 'click to copy the command'}
			</span>
		</button>
	</div>
</section>

<div class="live-head">
	<h2>what i'm up to</h2>
	<h2 class="contact-heading">get in touch</h2>
</div>
<section class="live cast" aria-label="what i'm up to">
	<!-- dressed like Dayoneof's own site, same as its event card -->
	<a class="t-dayoneof running" href={eventUrl('dayoneof')}>
		<h3 class="silk">running</h3>
		<p class="big-line">Dayoneof</p>
		<p>a month of daily videos, with Hack Club. i built the site and post mine on @darsh.builds.</p>
		<img class="dayo-mark" src="/img/e/dayoneof-wordmark.webp" alt="" />
	</a>

	<!-- dressed like the FraserHacks 2027 site: its sunset sky, Fredoka and the logo -->
	<a class="fh27 next" href={eventUrl('fraserhacks')}>
		<h3>coming up</h3>
		<p class="big-line">FraserHacks 2027</p>
		<p>Mississauga's largest high school hackathon is back. hacker interest forms are open now.</p>
		<img class="fh27-logo" src="/img/e/fh27-logo.webp" alt="" />
	</a>

	<a class="board {countless.mask} playing" href={countless.page}>
		<h3 class="silk">just finished</h3>
		<img class="die" src="/img/p/countless/tile.webp" alt="the placed cells of the Countless chip" />
		<p class="song">Countless</p>
		<p class="note">a chip that reads handwritten digits off an 8x8 image</p>
	</a>

	<div class="board green github">
		<h3 class="silk">recently on github</h3>
		<ul class="repos">
			{#each recent as r}
				{@const p = bySlug(r.slug)!}
				<li>
					<img class="thumb" class:cut={r.cut} src={r.img} alt="" loading="lazy" />
					<div><a href={repo(p)}>{p.title}</a><span class="lang">{r.lang}</span><p>{r.note}</p></div>
				</li>
			{/each}
		</ul>
	</div>

	<div class="contacts">
		{#each contacts as c}
			<a class="board {c.mask} contact" href={c.url}>
				<span class="pad" aria-hidden="true">
					<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
						{#if c.icon === 'email'}
							<rect x="2" y="4" width="20" height="16" rx="2" /><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7" />
						{:else if c.icon === 'github'}
							<path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4" /><path d="M9 18c-4.51 2-5-2-7-2" />
						{:else if c.icon === 'instagram'}
							<rect x="2" y="2" width="20" height="20" rx="5" /><circle cx="12" cy="12" r="4" /><path d="M17.5 6.5h.01" />
						{:else}
							<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6z" /><rect x="2" y="9" width="4" height="12" /><circle cx="4" cy="4" r="2" />
						{/if}
					</svg>
				</span>
				<span class="who"><strong>{c.label}</strong><span>{c.handle}</span></span>
			</a>
		{/each}
	</div>
</section>

<section class="section">
	<div class="section-head">
		<h2>(some) things i've made</h2>
		<a class="sky-link" href="/projects">all {projects.length} projects</a>
	</div>
	<div class="row3 cast">
		{#each featured as p}<ProjectCard {p} big />{/each}
	</div>
	<p class="on-sky tally">{built} hardware builds that actually exist, plus a pile of designs waiting on parts.</p>
</section>

<section class="section">
	<div class="section-head">
		<h2>things i run</h2>
		<a class="sky-link" href="/events">and where i've been</a>
	</div>
	<div class="row4">
		{#each ran as e}<EventCard {e} />{/each}
	</div>
</section>

<style>
	.about { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 48px; align-items: center; margin-bottom: 64px; }
	.about p { max-width: 60ch; margin-bottom: 12px; }
	/* a terminal window, darker than the sky, tilted like a board would be */
	.term {
		display: block; width: 300px; rotate: 3deg; text-align: left; cursor: pointer; color: #d5dce6;
		background: rgba(5, 10, 18, 0.92); border: 1.5px solid rgba(255, 255, 255, 0.18); border-radius: 8px; overflow: hidden;
		font: 500 15px/1.5 var(--mono);
	}
	.term-bar { display: flex; align-items: center; gap: 6px; padding: 8px 10px; background: rgba(255, 255, 255, 0.07); }
	.term-bar i { width: 10px; height: 10px; border-radius: 50%; background: #ff5f57; }
	.term-bar i:nth-child(2) { background: #febc2e; }
	.term-bar i:nth-child(3) { background: #28c840; }
	.term-bar span { margin-left: 8px; font-size: 12px; color: #7d8aa0; }
	.term-body { display: grid; gap: 4px; padding: 16px 18px 12px; }
	.term-note { color: #7d8aa0; }
	.term-line { color: #fff; font-weight: 700; font-size: 17px; white-space: nowrap; }
	.prompt { color: #46e07c; margin-right: 4px; }
	.cursor {
		display: inline-block; width: 0.6em; height: 1.1em; margin-left: 3px; vertical-align: -0.2em;
		background: var(--yellow); animation: cursor 1.1s steps(1) infinite;
	}
	@keyframes cursor { 50% { opacity: 0; } }
	.term-out { color: #7d8aa0; font-size: 13px; }
	.term-hint {
		display: block; padding: 8px 18px 12px; font-size: 12px; color: var(--yellow);
		border-top: 1px dashed rgba(255, 255, 255, 0.14);
	}
	.term:hover { border-color: var(--yellow); }
	.term:hover .term-line { text-decoration: underline; text-decoration-color: var(--yellow); text-underline-offset: 4px; }
	@media (prefers-reduced-motion: reduce) { .cursor { animation: none; } }

	.live-head { display: grid; grid-template-columns: 2.25fr 0.8fr; gap: 22px; align-items: end; margin-bottom: 16px; }
	.contact-heading { font-size: 20px; }
	.live {
		display: grid; gap: 22px; margin-bottom: 64px;
		grid-template-columns: 1fr 1.25fr 0.8fr;
		grid-template-areas: 'a b e' 'c d e';
	}
	.running { grid-area: a; }
	.t-dayoneof.running {
		position: relative; display: block; padding: 22px 26px; overflow: hidden;
		background: var(--bg); color: var(--fg); font-family: var(--text);
		border: 2px solid var(--line); border-radius: var(--radius); box-shadow: 6px 6px 0 var(--line);
	}
	.t-dayoneof.running h3 { color: var(--accent); }
	.t-dayoneof.running .big-line { font: 700 40px/1 var(--head); }
	.dayo-mark { position: absolute; right: 18px; top: 16px; width: 96px; rotate: 5deg; }
	.live a.running:hover .big-line { text-decoration-color: var(--accent); }
	.next { grid-area: b; }
	.playing { grid-area: c; }
	.github { grid-area: d; }
	.contacts { grid-area: e; display: grid; grid-template-rows: repeat(4, 1fr); gap: 14px; }
	.live a.board, .live a.running, .live a.next { text-decoration: none; }
	.live a.board:hover .song, .live a.running:hover .big-line { text-decoration: underline; text-decoration-color: var(--gold); text-underline-offset: 5px; }
	h3.silk { margin-bottom: 12px; }
	.big-line { font: 800 36px/1.05 var(--mono); margin-bottom: 10px; }
	.running p:not(.big-line), .next p:not(.big-line) { max-width: 34ch; font-size: 16px; }

	/* FraserHacks 2027's own sunset scene: its sky, sea and clouds */
	.fh27 {
		position: relative; display: block; overflow: hidden; padding: 22px 26px; color: #fff;
		font-family: 'Fredoka', var(--body); border-radius: 14px;
		background: url('/img/e/fh27-scene.webp') center bottom / cover, #b98cf2;
		border: 2px solid rgba(255, 255, 255, 0.7);
	}
	.fh27 h3 {
		display: inline-block; margin-bottom: 12px; padding: 2px 12px; border-radius: 999px;
		font: 600 14px 'Fredoka', var(--body); color: #5a4adf; background: rgba(255, 255, 255, 0.88);
	}
	.fh27 .big-line { font: 600 38px/1.05 'Fredoka', var(--body); text-shadow: 0 2px 10px rgba(90, 74, 223, 0.5); max-width: 9ch; }
	.fh27 p:not(.big-line) { max-width: 26ch; text-shadow: 0 1px 6px rgba(90, 74, 223, 0.7); }
	.fh27-logo { position: absolute; right: -4px; top: 50%; translate: 0 -50%; width: 46%; max-width: 240px; rotate: 4deg; filter: drop-shadow(0 6px 14px rgba(90, 74, 223, 0.35)); }
	.live a.next:hover .big-line { text-decoration: underline; text-decoration-color: #fff; text-underline-offset: 5px; }

	/* a blue board, so the chip's orange layout stands out against it */
	.playing h3.silk { margin-bottom: 10px; }
	.die { width: 100%; aspect-ratio: 1600 / 732; object-fit: cover; border: 3px solid var(--silk); border-radius: 3px; box-shadow: -4px 5px 0 rgba(0, 0, 0, 0.25); margin-bottom: 14px; }
	.song { font: 800 28px/1.1 var(--mono); margin-bottom: 4px; }
	.note { font-size: 15px; line-height: 1.35; }

	.repos { list-style: none; display: grid; gap: 14px; }
	.repos li { display: grid; grid-template-columns: 76px 1fr; column-gap: 14px; align-items: center; }
	.thumb { width: 76px; height: 54px; object-fit: cover; object-position: top; border: 2px solid var(--silk); border-radius: 3px; box-shadow: -3px 4px 0 rgba(0, 0, 0, 0.3); }
	.thumb.cut { object-fit: contain; border: 0; box-shadow: none; filter: drop-shadow(-3px 4px 0 rgba(0, 0, 0, 0.3)); }
	.repos a { font: 700 16px var(--mono); text-decoration-color: var(--gold); text-underline-offset: 3px; margin-right: 10px; }
	.repos p { font-size: 14px; margin: 2px 0 0; line-height: 1.35; }
	.lang { font-size: 13px; color: var(--gold); }

	/* each contact sits on a plated pad, the icon in silkscreen */
	.contact { display: flex; align-items: center; gap: 14px; text-decoration: none; padding: 14px 22px 14px 26px; }
	.pad {
		flex-shrink: 0; display: grid; place-items: center; width: 42px; height: 42px; border-radius: 50%;
		border: 3px solid var(--gold); box-shadow: inset 0 0 0 1.5px rgba(0, 0, 0, 0.25);
	}
	.pad svg { width: 20px; height: 20px; }
	.who { display: flex; flex-direction: column; min-width: 0; }
	.contact strong { font: 700 18px var(--mono); }
	.contact .who span { font-size: 13px; overflow-wrap: anywhere; opacity: 0.85; }
	.contact:hover strong { text-decoration: underline; text-decoration-color: var(--gold); text-underline-offset: 4px; }
	.contact:hover .pad { background: color-mix(in srgb, var(--gold) 25%, transparent); }

	.row3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; }
	.tally { margin-top: 18px; font-size: 16px; width: fit-content; }
	.row4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; }

	@media (max-width: 1100px) {
		.live { grid-template-columns: 1fr 1fr; grid-template-areas: 'a b' 'c d' 'e e'; }
		.contact-heading { display: none; }
		.contacts { grid-template-rows: none; grid-template-columns: repeat(4, 1fr); }
		.row4 { grid-template-columns: 1fr 1fr; }
	}
	@media (max-width: 800px) {
		.row3 { grid-template-columns: 1fr; }
		.contacts { grid-template-columns: 1fr 1fr; }
	}
	@media (max-width: 640px) {
		.about { grid-template-columns: 1fr; }
		.term-wrap { order: -1; }
		.term { width: 100%; max-width: 300px; rotate: 0deg; }
		.live { grid-template-columns: 1fr; grid-template-areas: 'a' 'b' 'c' 'd' 'e'; }
		.fh27-logo { width: 34%; top: 14px; translate: none; }
		.repos { grid-template-columns: 1fr; }
		.row4 { grid-template-columns: 1fr; }
	}
</style>
