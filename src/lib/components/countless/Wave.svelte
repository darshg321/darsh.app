<script lang="ts">
	import Fig from './Fig.svelte';
	// the first 400 ns of the RTL test (tb.fst) in GTKWave, cropped to the signals and traces
</script>

<Fig caption="waveform" wide>
	<div class="frame">
		<img
			src="/img/p/countless/waveform.webp"
			alt="GTKWave trace of the RTL test: clk, rst_n, ui_in, uo_out and uio_out over the first 400 ns"
			width="2084"
			height="268"
			loading="lazy"
			decoding="async"
		/>
	</div>
</Fig>

<style>
	.frame { background: #000; border-radius: 4px; overflow: hidden; line-height: 0; }
	.frame img { width: 100%; height: auto; }
</style>
