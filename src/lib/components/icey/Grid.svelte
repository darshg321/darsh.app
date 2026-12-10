<script lang="ts">
	import Fig from '../countless/Fig.svelte';

	// a writeup figure: photos and videos in a grid, each with a 1-2 word label
	export interface Item {
		src: string;
		label: string;
		w: number;
		h: number;
		/** set for videos: the still shown before it plays */
		poster?: string;
		/** silent clips loop like a gif; ones with sound get controls */
		loop?: boolean;
	}
	let {
		items,
		caption,
		cols = items.length,
		ratio,
		fit = 'cover',
		max
	}: {
		items: Item[];
		caption?: string;
		cols?: number;
		/** every cell the same shape, e.g. '3/2' */
		ratio?: string;
		/** contain: letterbox; free: images keep their own shape and transparency */
		fit?: 'cover' | 'contain' | 'free';
		/** cap the grid's width, e.g. '360px' for one upright video */
		max?: string;
	} = $props();
</script>

<Fig {caption} wide>
	<div class="grid {fit}" class:ratio={!!ratio} style:--cols={cols} style:--ratio={ratio} style:max-width={max}>
		{#each items as it}
			<figure>
				{#if it.poster}
					{#if it.loop}
						<video src={it.src} poster={it.poster} width={it.w} height={it.h} autoplay muted loop playsinline></video>
					{:else}
						<!-- svelte-ignore a11y_media_has_caption -->
						<video src={it.src} poster={it.poster} width={it.w} height={it.h} controls playsinline preload="none"></video>
					{/if}
				{:else}
					<img src={it.src} alt={it.label} width={it.w} height={it.h} loading="lazy" decoding="async" />
				{/if}
				<figcaption>{it.label}</figcaption>
			</figure>
		{/each}
	</div>
</Fig>

<style>
	.grid { display: grid; grid-template-columns: repeat(var(--cols), minmax(0, 1fr)); gap: 16px; align-items: end; margin: 0 auto; }
	figure { margin: 0; }
	img, video { display: block; width: 100%; height: auto; border-radius: 4px; }
	video { background: #000; }
	/* cut-out renders and plots sit straight on the board */
	.free img { border-radius: 0; filter: drop-shadow(-4px 5px 0 rgba(0, 0, 0, 0.3)); }
	.ratio img, .ratio video { aspect-ratio: var(--ratio); object-fit: cover; }
	.ratio.contain img { object-fit: contain; }
	.ratio.contain video { object-fit: contain; }
	figcaption { font: 500 11.5px var(--mono); opacity: 0.7; margin-top: 6px; }
	@media (max-width: 640px) {
		.grid { grid-template-columns: repeat(min(var(--cols), 2), minmax(0, 1fr)); }
	}
</style>
