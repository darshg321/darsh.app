"""Builds src/lib/data/countless-proof.json from the fpgas.online run.

    python scripts/countless-proof.py <countless proof dir> > src/lib/data/countless-proof.json

fpgas-online/hw_all_raw.txt: what board 4 returned for all 1797 sklearn digits
(`R idx uo uio_after8 uio_after9 useg s0..s9`). reference/model_all.txt: the labels and what the model says
(`idx label rows uo useg uio s0..s9`).
"""
import json, sys

d = sys.argv[1]

hw = {}
for line in open(f'{d}/fpgas-online/hw_all_raw.txt'):
    p = line.split()
    if p[:1] == ['R']:
        uo, u9, seg = int(p[2], 16), int(p[4], 16), int(p[5], 16)
        hw[int(p[1])] = (uo, u9, seg)

model = {}
for line in open(f'{d}/reference/model_all.txt'):
    p = line.split()
    if len(p) >= 6 and p[0].isdigit():
        model[int(p[0])] = (int(p[1]), int(p[3], 16), int(p[5], 16), int(p[4], 16))

assert len(hw) == len(model) == 1797
print(json.dumps({
    'online': {
        # [label, best, second, confidence] as the board returned them, for the 10 images on camera
        'results': [[model[i][0], hw[i][0] & 15, hw[i][0] >> 4, hw[i][1] & 15] for i in range(10)],
        'matchModel': sum(hw[i] == model[i][1:] for i in hw),
    },
}, separators=(',', ':')))
