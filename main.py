import json, os, re

M = {'happy': 'yay', 'sad': 'sorry', 'tired': 'rest', 'anxious': 'breathe',
     'angry': 'vent', 'excited': 'woohoo', 'lonely': 'beside', 'bored': 'game'}
B = 'chatbot assistant stupid idiot dumb pathetic loser whatever'
F = re.compile(r'[^\W_]+').findall


def N(s):
    return [w for w in F(s) if w != 'I' and w[0].isupper()]


i = os.getenv('MAKEFUN_INPUT_DIR', '/input')
o = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
f = [x for x in os.listdir(i) if x[-3:] == '.in'][0]
d = json.load(open(i + '/' + f))
m = d['message']
w = {x.lower() for x in F(m) if len(x) > 2}
r = []
for h in d['history']:
    t = h[6:]
    if h[:6] == 'user: ' and w & {x.lower() for x in F(t) if len(x) > 2}:
        r += [n for n in N(t) if n not in r]
n = N(m)
a = [x for x in F(m) if len(x) > 2 and x.lower() not in B]
p = f"Oh {d['name']}, {M[d['mood']]}!"
if r:
    p += ' I remember ' + ', '.join(r) + '.'
p += ' Tell me about ' + a[0] + '.' if a else ' Tell me more.'
c = [h[11:] for h in d['history'] if h[:11] == 'companion: ']
if c and [x.lower() for x in F(p)] == [x.lower() for x in F(c[-1])]:
    p += ' Tell me more.'
json.dump({'reply': p, 'remember': [' '.join(n)] if n else []}, open(o + '/' + f[:-3] + '.out', 'w'))
