<script lang="ts">
	import Fig from './Fig.svelte';
	import wave from '#lib/data/countless-wave.json';

	// the top-level pins from the RTL test, one entry per clock: [rst_n, ui_in, uo_out, uio_out]
	const cycles = wave.cycles as [number, number, number, number][];
	const N = cycles.length;
	const L = 70, CW = 46, RH = 30, TOP = 12;
	const W = L + N * CW;
	const names = ['clk', 'rst_n', 'ui_in', 'uo_out', 'uio_out'];
	const H = TOP + names.length * RH + 6;
	const y = (i: number) => TOP + i * RH + RH / 2;
	const x = (c: number) => L + c * CW;
	const hex = (v: number) => v.toString(16).padStart(2, '0');

	const h = RH * 0.3;
	const clk =
		`M${L},${y(0) + h}` +
		cycles.map((_, c) => ` L${x(c)},${y(0) + h} L${x(c)},${y(0) - h} L${x(c) + CW / 2},${y(0) - h} L${x(c) + CW / 2},${y(0) + h}`).join('') +
		` L${W},${y(0) + h}`;
	const rst = cycles
		.map(([r], c) => {
			const yy = y(1) + (r ? -h : h);
			return `${c ? 'L' : 'M'}${x(c)},${yy} L${x(c + 1)},${yy}`;
		})
		.join(' ');

	// bus segments, merged while the value holds; inputs change half a clock early
	function segs(k: number, off: number) {
		const out: { x0: number; x1: number; v: string }[] = [];
		let s = 0;
		for (let c = 1; c <= N; c++) {
			if (c === N || cycles[c][k] !== cycles[s][k]) {
				out.push({ x0: Math.max(L, x(s + off)), x1: Math.min(W, x(c + off)), v: hex(cycles[s][k]) });
				s = c;
			}
		}
		return out;
	}
	const buses = [
		{ row: 2, segs: segs(1, -0.5) },
		{ row: 3, segs: segs(2, 0) },
		{ row: 4, segs: segs(3, 0) }
	];
	const shape = (x0: number, x1: number, yy: number) => {
		const e = 3;
		return `M${x0},${yy} L${x0 + e},${yy - h} L${x1 - e},${yy - h} L${x1},${yy} L${x1 - e},${yy + h} L${x0 + e},${yy + h} Z`;
	};
</script>

<Fig caption="waveform" wide>
	<div class="wrap">
		<div class="names" style:height="{H}px">
			{#each names as n, i}<span style:top="{y(i) - 8}px">{n}</span>{/each}
		</div>
		<div class="scroll">
			<svg viewBox="{L} 0 {W - L} {H}" width={W - L} height={H} role="img" aria-label="waveform">
				{#each Array(N + 1) as _, c}<line class="grid" x1={x(c)} x2={x(c)} y1="4" y2={H - 4} />{/each}
				<path class="bit" d={clk} />
				<path class="bit" d={rst} />
				{#each buses as b}
					{#each b.segs as s}
						<path class="bus" d={shape(s.x0, s.x1, y(b.row))} />
						{#if s.x1 - s.x0 > 18}<text x={(s.x0 + s.x1) / 2} y={y(b.row) + 4} text-anchor="middle">{s.v}</text>{/if}
					{/each}
				{/each}
			</svg>
		</div>
	</div>
</Fig>

<style>
	.wrap { display: grid; grid-template-columns: 70px minmax(0, 1fr); background: #000; border-radius: 4px; padding: 6px 0; }
	.names { position: relative; border-right: 1px solid #333; }
	.names span { position: absolute; left: 10px; font: 600 12px var(--mono); color: #ddd; }
	.scroll { overflow-x: auto; }
	svg { display: block; }
	.grid { stroke: #222; }
	.bit { fill: none; stroke: #3ddc5f; stroke-width: 1.4; }
	.bus { fill: none; stroke: #3ddc5f; stroke-width: 1.2; }
	text { font: 500 11px var(--mono); fill: #fff; }
</style>
