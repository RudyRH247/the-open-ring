import glob,os
def load_table(path='data/SPARC_Lelli2016c.mrt'):
    rows={}
    for l in open(path):
        p=l.split()
        if len(p)>=18 and p[0] and not l.startswith(('#','=','-')):
            try:
                rows[p[0]]=dict(T=int(p[1]),D=float(p[2]),inc=float(p[5]),Q=int(p[17]))
            except ValueError: pass
    return rows
