"""Builds src/lib/data/countless-wave.json: the top-level pins of countless's RTL test, one entry per clock.

    fst2vcd tb.fst > tb.vcd   (tb.fst from the test action's artifact)
    python scripts/countless-wave.py tb.vcd [clocks] > src/lib/data/countless-wave.json
"""
import json, sys

vcd = sys.argv[1]
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 100
wanted = {'tb.clk', 'tb.rst_n', 'tb.ui_in', 'tb.uo_out', 'tb.uio_out'}
ids, scope, changes, t, header = {}, [], {}, 0, True
for line in open(vcd):
    line = line.strip()
    if header:
        p = line.split()
        if p[:1] == ['$scope']: scope.append(p[2])
        elif p[:1] == ['$upscope']: scope.pop()
        elif p[:1] == ['$var'] and '.'.join(scope + [p[4]]) in wanted: ids.setdefault(p[3], []).append(p[4])
        elif line.startswith('$enddefinitions'): header = False
        continue
    if not line: continue
    if line[0] == '#': t = int(line[1:]); continue
    v, i = line[1:].split() if line[0] in 'bB' else (line[0], line[1:])
    for n in ids.get(i, []):
        changes.setdefault(n, []).append((t, int(v, 2) if set(v) <= {'0', '1'} else None))

def at(name, time):
    v = None
    for tt, vv in changes[name]:
        if tt > time: break
        v = vv
    return v

rises = [tt for tt, v in changes['clk'] if v == 1][:limit]
print(json.dumps({
    # per clock: [rst_n, ui_in, uo_out, uio_out]; ui_in as driven before the edge, outputs after it
    'cycles': [[at('rst_n', r - 1) or 0, at('ui_in', r - 1) or 0, at('uo_out', r + 1) or 0, at('uio_out', r + 1) or 0] for r in rises],
}, separators=(',', ':')))
