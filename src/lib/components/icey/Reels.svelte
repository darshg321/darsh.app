<script lang="ts">
	import Grid from './Grid.svelte';
</script>

<Grid cols={2} max="640px" items={[
	{ src: '/video/icey-reel.mp4', poster: '/img/p/icey/icey-reel-poster.webp', label: 'reel', w: 720, h: 1280 },
	{ src: '/video/icey-offscript.mp4', poster: '/img/p/icey/icey-offscript-poster.webp', label: 'Off-Script', w: 720, h: 1280 }
]} />
