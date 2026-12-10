<script lang="ts">
	import Grid from './Grid.svelte';
</script>

<Grid fit="free" items={[{ src: '/img/p/icey/render-hd.webp', label: 'render', w: 2400, h: 1117 }]} />

<Grid fit="free" cols={2} items={[
	{ src: '/img/p/icey/layer-f-cu.webp', label: 'top layer', w: 1601, h: 1230 },
	{ src: '/img/p/icey/layer-in1-cu.webp', label: 'layer 2', w: 1601, h: 1230 },
	{ src: '/img/p/icey/layer-in2-cu.webp', label: 'layer 3', w: 1601, h: 1230 },
	{ src: '/img/p/icey/layer-b-cu.webp', label: 'bottom layer', w: 1600, h: 1230 }
]} />

<Grid fit="free" items={[{ src: '/img/p/icey/schematic-w.webp', label: 'schematic', w: 2400, h: 1661 }]} />

<Grid fit="free" max="640px" items={[{ src: '/img/p/icey/back-t.webp', label: 'back', w: 913, h: 699 }]} />
