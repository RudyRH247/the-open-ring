
# Extract the first json code block from issue bodies 14-24, run the repo validator on it.
import re, json, subprocess, pathlib, sys
D = pathlib.Path(__file__).parent
F = chr(96)*3
out = {}
for n in range(14, 25):
    body = (D/'issues'/f'{n}.md').read_text()
    blocks = re.findall(F + r'json\n(.*?)\n' + F, body, re.S)
    if not blocks:
        out[n] = {'json': False}; continue
    c = json.loads(blocks[0])
    p = D/'claims'/f'{n}.json'; p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(c, indent=1))
    r = subprocess.run([sys.executable, '/workspace/open-ring-publish/stage/validate_claim.py', str(p)], capture_output=True, text=True)
    out[n] = {'json': True, 'id': c['id'], 'validator_exit': r.returncode, 'validator_out': r.stdout.strip()}
json.dump(out, open(D/'validator_results.json','w'), indent=1)
for k,v in out.items(): print(k, v.get('id'), v.get('validator_exit'), v.get('validator_out','')[:150].replace('\n',' | '))

