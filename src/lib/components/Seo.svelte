<script lang="ts">
	import { page } from '$app/state';
	import { SITE, NAME, PHOTO } from '#lib/seo.js';

	// title is the whole <title>; image is a site path (jpg/png, so every link preview can show it)
	let {
		title,
		description,
		image = PHOTO,
		type = 'website'
	}: { title: string; description: string; image?: string; type?: string } = $props();
	const url = $derived(SITE + page.url.pathname);
</script>

<svelte:head>
	<title>{title}</title>
	<meta name="description" content={description} />
	<meta name="author" content={NAME} />
	<meta property="og:type" content={type} />
	<meta property="og:site_name" content={NAME} />
	<meta property="og:title" content={title} />
	<meta property="og:description" content={description} />
	<meta property="og:url" content={url} />
	<meta property="og:image" content={SITE + image} />
	<meta name="twitter:card" content="summary" />
	<meta name="twitter:title" content={title} />
	<meta name="twitter:description" content={description} />
	<meta name="twitter:image" content={SITE + image} />
</svelte:head>
