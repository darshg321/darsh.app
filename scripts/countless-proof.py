"""Builds src/lib/data/countless-proof.json from the two hardware runs.

    python scripts/countless-proof.py <countless-fpga-proof dir> <countless-icey-proof dir> > src/lib/data/countless-proof.json

fpgas.online: hw100_raw.txt (what the board returned for the first 100 sklearn digits), exp100.txt (what the
simulation says it should be) and tgt100.txt (the labels). Icey: results.csv, all 1,797 digits.
"""
import csv, json, re, sys

online, icey = sys.argv[1], sys.argv[2]

def parse(path):
    out = []
    for line in open(path):
        m = re.search(r'best=(\d+) second=(\d+) conf=(\d+)', line)
        if m: out.append([int(x) for x in m.groups()])
    return out

hw, exp = parse(f'{online}/hw100_raw.txt'), parse(f'{online}/exp100.txt')
labels = [int(x) for x in re.findall(r'\d', open(f'{online}/tgt100.txt').read())][:len(hw)]
assert len(hw) == len(exp) == len(labels) == 100

print(json.dumps({
    'online': {
        # [label, best, second, confidence] as the board returned them
        'results': [[labels[i]] + hw[i] for i in range(len(hw))],
        'matchSim': sum(h == e for h, e in zip(hw, exp)),
    },
}, separators=(',', ':')))
