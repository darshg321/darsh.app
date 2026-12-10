<script lang="ts">
	import Fig from './Fig.svelte';
</script>

<Fig caption="Icey" wide>
	<div class="head">
		<figure class="session">
			<!-- svelte-ignore a11y_media_has_caption -->
			<video src="/video/countless-icey-session.mp4" poster="/img/p/countless/icey-session-poster.webp" controls playsinline preload="none" width="1014" height="932"></video>
			<figcaption>terminal session</figcaption>
		</figure>
		<img class="icey" src="/img/cut/icey.webp" alt="the Icey board" width="900" height="852" loading="lazy" />
	</div>

	<figure class="digits">
		<img src="/img/p/countless/icey-digits.webp" alt="digits with Icey's answer above each" width="1260" height="893" loading="lazy" />
		<figcaption>board answers</figcaption>
	</figure>
</Fig>

<style>
	.head { display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr); gap: 18px; align-items: center; margin-bottom: 20px; }
	.icey { width: 85%; height: auto; margin: 0 auto; filter: drop-shadow(-4px 5px 0 rgba(0, 0, 0, 0.4)); }
	.session { margin: 0; }
	.session video { width: 100%; height: auto; border-radius: 4px; background: #000; }
	figcaption { font: 500 11.5px var(--mono); opacity: 0.7; margin-top: 6px; }
	.digits { margin: 0; }
	.digits img { width: 100%; height: auto; border-radius: 4px; background: #fff; }
	@media (max-width: 640px) {
		.head { grid-template-columns: 1fr; }
		.icey { width: 55%; }
	}
</style>
