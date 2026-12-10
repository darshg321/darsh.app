<script lang="ts">
	import Fig from './Fig.svelte';
	// GTKWave on the cocotb tests' tb.fst: the first images, then debug mode and 7-seg mode
	const shots = [
		{ src: '/img/p/countless/wave-image.webp', h: 318, label: 'images', alt: 'GTKWave trace of the first 700 ns: reset, START on row 0, rows 1-7, full, valid, and the results of images 0-2' },
		{ src: '/img/p/countless/wave-debug.webp', h: 338, label: 'debug, 7-seg', alt: 'GTKWave trace of debug mode reading the 10 digit scores, then 7-seg mode showing image 1 as segments 06' }
	];
</script>

<Fig caption="waveform" wide>
	{#each shots as s}
		<figure>
			<div class="frame">
				<img src={s.src} alt={s.alt} width="1600" height={s.h} loading="lazy" decoding="async" />
			</div>
			<figcaption>{s.label}</figcaption>
		</figure>
	{/each}
</Fig>

<style>
	figure { margin: 0; }
	figure + figure { margin-top: 16px; }
	.frame { background: #000; border-radius: 4px; overflow: hidden; line-height: 0; }
	.frame img { width: 100%; height: auto; }
	figcaption { font: 500 11.5px var(--mono); opacity: 0.7; margin-top: 6px; }
</style>
