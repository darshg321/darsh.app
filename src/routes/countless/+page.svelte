<script lang="ts">
	import Writeup from '#lib/components/Writeup.svelte';
	import { bySlug } from '#lib/data/projects.js';
	import src from '#lib/content/writeups/countless.md?raw';
</script>

<Writeup p={bySlug('countless')!} {src} />
