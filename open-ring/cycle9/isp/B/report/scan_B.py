import re,subprocess,json,sys,os
os.chdir(sys.argv[1])
files=subprocess.check_output(['git','ls-files','*.lean'],text=True).split()+['lakefile.toml']
pats={'sorry':r'\bsorry\b','admit':r'\badmit\b','native_decide':r'native_decide','decide := true':r'decide := true','implemented_by':r'implemented_by','extern':r'\bextern\b','axiom':r'^\s*(private\s+|protected\s+)?axiom\b','unsafe':r'\bunsafe\b','partial def':r'partial def','opaque':r'\bopaque\b','set_option':r'set_option','debug.':r'debug\.','skipKernelTC':r'skipKernelTC','maxRecDepth':r'maxRecDepth','maxHeartbeats':r'maxHeartbeats','#eval':r'#eval','run_cmd':r'run_cmd','run_tac':r'run_tac','run_elab':r'run_elab','initialize':r'\binitialize\b','builtin_initialize':r'builtin_initialize','elab':r'\belab\b','macro':r'\bmacro\b','syntax':r'\bsyntax\b','macro_rules':r'macro_rules','notation':r'\bnotation\b','infix':r'\binfix','prefix':r'\bprefix\b','postfix':r'\bpostfix\b','local instance':r'local instance','scoped instance':r'scoped instance','instance':r'\binstance\b','attribute [':r'attribute \[','@[reducible':r'@\[reducible','@[irreducible':r'@\[irreducible','ofReduceBool':r'ofReduceBool','trustCompiler':r'trustCompiler','addDecl':r'addDecl','Environment':r'Environment','Lean.Elab':r'Lean\.Elab','import Lean':r'import Lean'}
counts={k:0 for k in pats}; hits=[]
for f in files:
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for k,p in pats.items():
            if re.search(p,l):
                counts[k]+=1; hits.append((f,i,k,l.rstrip()[:160]))
cfg=open('lakefile.toml').read()+open('lake-manifest.json').read()
for k in ['moreLeanArgs','moreServerArgs','weakLeanArgs','precompileModules','"-D','-D']:
    print('lakecfg',k,cfg.count(k))
print('leanOptions block:',re.findall(r'\[leanOptions\][^\[]*',open('lakefile.toml').read()))
urls=re.findall(r'"url":\s*"([^"]+)"',open('lake-manifest.json').read())
print('nonstd urls:',[u for u in urls if not (u.startswith('https://github.com/leanprover-community') or u.startswith('https://github.com/leanprover/'))])
print('files',len(files))
print(json.dumps({k:v for k,v in counts.items() if v}))
for h in hits: print('HIT %s:%d [%s] %s'%h)
