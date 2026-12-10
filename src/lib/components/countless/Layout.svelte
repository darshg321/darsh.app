<script lang="ts">
	import Fig from './Fig.svelte';

	// the placed cells: a 1600px render on the page, and a 4200px one behind the magnifier
	const views = [
		{ id: 'cells', label: 'cells', src: '/img/p/countless/tile.webp', hd: '/img/p/countless/tile-hd.webp', w: 1600, h: 732 },
		{ id: 'metal', label: 'routing', src: '/img/p/countless/layout.webp', hd: '', w: 1000, h: 457 }
	];
	let view = $state('cells');
	const v = $derived(views.find((x) => x.id === view)!);

	const Z = 4; // magnification
	const R = 170; // lens size
	let lens = $state<{ x: number; y: number; w: number; h: number } | null>(null);
	let hdWanted = $state(false);

	function move(e: PointerEvent) {
		if (!v.hd) return;
		const r = (e.currentTarget as HTMLElement).getBoundingClientRect();
		hdWanted = true;
		lens = { x: e.clientX - r.left, y: e.clientY - r.top, w: r.width, h: r.height };
	}
</script>

<svelte:head>
	{#if hdWanted}<link rel="preload" as="image" href={views[0].hd} />{/if}
</svelte:head>

<Fig caption="layout" wide>
	<div class="tabs" role="tablist">
		{#each views as t}
			<button type="button" role="tab" aria-selected={view === t.id} class:on={view === t.id} onclick={() => { view = t.id; lens = null; }}>{t.label}</button>
		{/each}
		<a class="viewer" href="https://gds-viewer.tinytapeout.com/?pdk=gf180mcuD&model={encodeURIComponent('https://www.darsh.app/files/countless/countless.oas')}">3D view ↗</a>
	</div>
	<!-- svelte-ignore a11y_no_static_element_interactions -->
	<div
		class="frame"
		class:zoomable={!!v.hd}
		onpointermove={move}
		onpointerdown={move}
		onpointerleave={(e) => { if (e.pointerType === 'mouse') lens = null; }}
	>
		<img src={v.src} alt="the {v.label} of Countless" width={v.w} height={v.h} loading="lazy" decoding="async" />
		{#if lens && v.hd}
			<span
				class="lens"
				style:left="{lens.x - R / 2}px"
				style:top="{lens.y - R / 2}px"
				style:width="{R}px"
				style:height="{R}px"
				style:background-image="url({v.hd})"
				style:background-size="{lens.w * Z}px {lens.h * Z}px"
				style:background-position="{-(lens.x * Z - R / 2)}px {-(lens.y * Z - R / 2)}px"
			></span>
		{/if}
	</div>
</Fig>

<style>
	.tabs { display: flex; gap: 6px; flex-wrap: wrap; align-items: center; margin-bottom: 12px; }
	.tabs button {
		font: 600 13px var(--mono); color: inherit; cursor: pointer; padding: 5px 10px; border-radius: 4px;
		background: rgba(255, 255, 255, 0.06); border: 1.5px solid color-mix(in srgb, currentColor 30%, transparent);
	}
	.tabs button.on { background: var(--yellow); color: var(--black); border-color: var(--yellow); }
	.viewer { margin-left: auto; font: 700 13px var(--mono); text-decoration-color: var(--gold); text-underline-offset: 3px; color: inherit; }
	.frame { position: relative; border-radius: 4px; overflow: hidden; line-height: 0; }
	.frame img { width: 100%; height: auto; }
	.zoomable { cursor: zoom-in; touch-action: pan-y; }
	.lens {
		position: absolute; pointer-events: none; border-radius: 50%; background-repeat: no-repeat;
		border: 3px solid var(--gold); box-shadow: 0 6px 18px rgba(0, 0, 0, 0.55); background-color: #222;
	}
</style>
