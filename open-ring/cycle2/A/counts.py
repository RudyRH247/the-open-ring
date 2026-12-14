from sparc_common import *
rows=load_table()
files={os.path.basename(f)[:-11] for f in glob.glob('data/rotmod/*_rotmod.dat')}
print(len(rows), len(files), sorted(files^set(rows)))
for q in (1,2,3):
  for inc in (0,30,40,45,50,60):
    print('Q<=%d inc>=%d: %d'%(q,inc,sum(1 for g in rows.values() if g['Q']<=q and g['inc']>=inc)))
