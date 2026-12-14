
used = list(range(0,32))+list(range(100,164))+list(range(1000,1064))+list(range(2000,2256))+[9001]+list(range(9100,9164))+list(range(3000,3064))+list(range(4000,4256))
design = list(range(900,964)); conf = list(range(5000,5256))
assert not set(design)&set(used) and not set(conf)&set(used) and not set(design)&set(conf)
ints=[]
for s in used+design+conf:
    cis = range(0,7) if s<=23 else [0]
    ints += [7919*s+13, 9000011*s+17] + [1000003*s+101*c+7 for c in cis]
print('n ints', len(ints), 'dups', len(ints)-len(set(ints)))
