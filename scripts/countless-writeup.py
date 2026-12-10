"""Lays countless's docs/writeup.md out for /countless.

    python scripts/countless-writeup.py <countless repo> > src/lib/content/writeups/countless.md

The writing is copied as is (hard-wrapped lines are joined back into paragraphs). Paragraphs are split after
the sentences listed below so a short snippet from the repo can sit right after the sentence it shows, and the
proof figures go between Output and Next steps. The parts the 12/10/26 update made outdated are greyed out, and
the update itself goes at the bottom.
"""
import re, subprocess, sys, textwrap

repo = sys.argv[1]
REF = '8ab2db0'
src = open(f'{repo}/docs/writeup.md').read()
paras = []
for b in (b for b in re.split(r'\n\s*\n', src) if b.strip()):
    paras.append(b.strip() if b.lstrip().startswith('#') else ' '.join(l.strip() for l in b.splitlines()).strip())

def code(lang, path, a, b=None):
    # snippets come from the commit the page links them to (ref in src/routes/countless/+page.svelte)
    L = subprocess.run(['git', '-C', repo, 'show', f'{REF}:{path}'], capture_output=True, text=True, check=True).stdout.splitlines()
    b = b or a
    return f"```{lang} {path}#L{a}" + (f"-L{b}" if b != a else '') + '\n' + textwrap.dedent('\n'.join(L[a - 1:b])) + '\n```'

def fmt(p):
    # formatting only: link the repo name, and plain inline code instead of triple backticks
    p = p.replace('darshg321/Icey', '[darshg321/Icey](https://github.com/darshg321/Icey)', 1)
    return re.sub(r'```(.+?)```', r'`\1`', p)

def old(*items):
    """greyed out: written before the update, no longer true"""
    return ['<div class="old">', *items, '</div>']

def para(start, *cuts):
    """the paragraph starting with `start`, split after each (sentence end, snippet) pair"""
    p = next(x for x in paras if x.startswith(start))
    out, rest = [], p
    for anchor, snippet in cuts:
        i = rest.index(anchor) + len(anchor)
        out += [fmt(rest[:i].strip()), snippet]
        rest = rest[i:]
    if rest.strip():
        out.append(fmt(rest.strip()))
    return out

making = para(
    'We start in weights.py',
    ('it just happened to produce the most accuracy later on.', code('python', 'src/weights.py', 5)),
    ('where if a pixel is filled in it gets 1 added to that position in the matrix.', code('python', 'src/weights.py', 13, 14)),
    ('if it\'s filled is less than 5% of the time it gets a negative weight.', code('python', 'src/weights.py', 3, 4)),
)
processing = para(
    'Verilog has this',
    ('i can quickly get the score of each digit.', code('verilog', 'src/project.v', 62, 63)),
    ('in using weird signed annoyances.', code('verilog', 'src/project.v', 80)),
    ('with a high that gets continually updated in a for loop.', code('verilog', 'src/project.v', 90, 91)),
)
output = para(
    'Since a digit',
    ('4 are for the second highest scoring digit.', code('verilog', 'src/project.v', 103)),
    ('which is highest score - second highest score.', code('verilog', 'src/project.v', 104)),
)
# the update: everything from its heading on, as written
update = paras[paras.index('## Update 12/10/26'):]
# the repo has Weights as ### but New pinout and Efficiencies as ##; all three sit under the update, so all ###
update = ['#' + x if x in ('## New pinout', '## Efficiencies') else x for x in update]

out = [
    fmt(paras[1]),  # the one-line intro; the "# Countless Writeup" title is the page's h1
    '## Inspiration', *para('I was inspired'),
    '## Making it', *para('Unlike what'),
    *making[:2], *old(*making[2:]),
    *para(
        'Now, we have a weight',
        ('Similarly, if the weight is -1 and the pixel is empty, the score is increased.', code('python', 'src/accuracy.py', 12, 13)),
        ('We can now simply take the highest score, and that\'s our digit!', code('python', 'src/accuracy.py', 41)),
    ),
    '## Verilog',
    *para(
        'Implementing this',
        ('to output the weights as a Verilog module that I could use in my main project.v.', code('python', 'src/generate_verilog.py', 36, 37)),
    ),
    '### Input',
    *para(
        'I initialize',
        ('utilizing all 8 inputs for maximum speed.', code('verilog', 'src/project.v', 17, 19)),
    ),
    '### Processing',
    processing[0], *old(*processing[1:4]), *processing[4:],
    '### Output',
    *output[:2], *old(*output[2:]),
    '## Simulation', '{{waveform}}',
    '## Hardware', '{{fpga-online}}', '{{icey}}',
    '## Layout', '{{layout}}',
    *old('## Next steps', *para('There are quite')),
    *update,
]
print('\n\n'.join(out) + '\n')
