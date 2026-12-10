<script lang="ts">
	import type { Snippet } from 'svelte';
	// a figure inside a writeup: an inset panel on the board with a silkscreen caption
	let { caption, wide = false, children }: { caption?: string; wide?: boolean; children: Snippet } = $props();
</script>

<figure class="fig" class:wide>
	{@render children()}
	{#if caption}<figcaption>{caption}</figcaption>{/if}
</figure>

<style>
	.fig {
		--pos: var(--yellow);
		--neg: #4f8fe8;
		--ok: #46e07c;
		--bad: #f0645a;
		--line: color-mix(in srgb, currentColor 22%, transparent);
		margin: 28px 0;
		padding: 20px 22px 16px;
		border: 1.5px solid var(--line);
		border-radius: 6px;
		background: rgba(255, 255, 255, 0.035);
	}
	.wide { margin-left: -24px; margin-right: -24px; }
	figcaption {
		margin-top: 10px; text-align: center;
		font: 600 12px var(--mono); opacity: 0.6;
	}
	@media (max-width: 640px) {
		.fig { padding: 16px 14px 12px; }
		.wide { margin-left: -10px; margin-right: -10px; }
	}
</style>
