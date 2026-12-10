<script lang="ts">
	import Writeup from '#lib/components/Writeup.svelte';
	import { bySlug } from '#lib/data/projects.js';
	import src from '#lib/content/writeups/countless.md?raw';
	import fpgaOnline from '#lib/components/countless/ProofOnline.svelte';
	import icey from '#lib/components/countless/ProofIcey.svelte';
	import layout from '#lib/components/countless/Layout.svelte';
	import waveform from '#lib/components/countless/Wave.svelte';

	// each of these can be placed in countless.md with a line that's just {{name}}
	const figures = { waveform, 'fpga-online': fpgaOnline, icey, layout };
</script>

<Writeup p={bySlug('countless')!} {src} {figures} ref="8ab2db0" />
