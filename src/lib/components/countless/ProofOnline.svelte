<script lang="ts">
	import Fig from './Fig.svelte';
	import proof from '#lib/data/countless-proof.json';

	// the camera run showed images 0-9 in 7-seg mode; the sprite is 5×2 frames of the 7-segment display.
	// a dot on the display is low confidence (under 3)
	const shown = proof.online.results.slice(0, 10);
</script>

<Fig caption="fpgas.online" wide>
	<div class="pair">
		<figure>
			<!-- svelte-ignore a11y_media_has_caption -->
			<video src="/video/countless-board4-seg.mp4" poster="/img/p/countless/board4-seg-poster.webp" autoplay muted loop playsinline width="720" height="608"></video>
			<figcaption>board camera</figcaption>
		</figure>
		<figure>
			<img src="/img/p/countless/fpgas-online-seg.webp" alt="the fpgas.online board page: the camera and the REPL during the 7-seg run" width="1000" height="660" loading="lazy" />
			<figcaption>board page</figcaption>
		</figure>
	</div>

	<ol class="segs">
		{#each shown as [label, best, , conf], i}
			<li>
				<span class="frame" style:background-position="{(i % 5) * 25}% {Math.floor(i / 5) * 100}%" role="img" aria-label="7-segment display for image {i}"></span>
				<span class="res" class:wrong={best !== label}>
					<strong>{label}</strong> → {best}{#if conf < 3}.{/if}
				</span>
			</li>
		{/each}
	</ol>
</Fig>

<style>
	.pair { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.15fr); gap: 14px; align-items: start; }
	figure { margin: 0; }
	video, img { width: 100%; height: auto; border-radius: 4px; background: #000; }
	figcaption { font: 500 11.5px var(--mono); opacity: 0.7; margin-top: 6px; }
	.segs { list-style: none; display: grid; grid-template-columns: repeat(5, 1fr); gap: 10px; margin-top: 16px; }
	.frame {
		display: block; aspect-ratio: 200 / 300; border-radius: 3px;
		background: url('/img/p/countless/7seg-seg.webp') 0 0 / 500% 200% no-repeat;
	}
	.res { display: block; margin-top: 5px; font: 600 12px var(--mono); }
	.res strong { color: var(--yellow); }
	.res.wrong { color: var(--bad); }
	.res.wrong strong { color: inherit; }
	@media (max-width: 640px) {
		.pair { grid-template-columns: 1fr; }
		.segs { grid-template-columns: repeat(2, 1fr); }
	}
</style>
