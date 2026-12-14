import glob, os
def load_table(path='data/SPARC_Lelli2016c.mrt'):
    L=open(path).read().split('\n')[98:]
    t={}
    for l in L:
        s=l.split()
        if len(s)<18: continue
        t[s[0]]=dict(T=int(s[1]),D=float(s[2]),Inc=float(s[5]),L36=float(s[7]),Vflat=float(s[15]),Q=int(s[17]))
    return t
def load_rot(name,d='data'):
    rows=[]
    for l in open(f'{d}/{name}_rotmod.dat'):
        if l.startswith('#') or not l.strip(): continue
        rows.append([float(x) for x in l.split()])
    return rows
