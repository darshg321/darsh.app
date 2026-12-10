<script lang="ts">
	import Writeup from '#lib/components/Writeup.svelte';
	import { bySlug } from '#lib/data/projects.js';
	import src from '#lib/content/writeups/icey.md?raw';
	import hero from '#lib/components/icey/Hero.svelte';
	import life from '#lib/components/icey/Life.svelte';
	import demos from '#lib/components/icey/Demos.svelte';
	import reels from '#lib/components/icey/Reels.svelte';
	import build from '#lib/components/icey/Build.svelte';

	// each of these can be placed in icey.md with a line that's just {{name}}
	const figures = { hero, life, demos, reels, build };
</script>

<Writeup p={bySlug('icey')!} {src} {figures} />
