
import json,re
B='/workspace/open-ring/sources/upload1/evidence_bundle/'
T=json.load(open(B+'elf/theory_log.json'))
for i,e in enumerate(T):
    p,a=e.get('predicted'),e.get('actual')
    sp=sum(p) if isinstance(p,list) else None; sa=sum(a) if isinstance(a,list) else None
    print(i,'n',len(a) if isinstance(a,list) else None,'sum_pred',sp,'sum_act',sa,'baseline_score',e.get('baseline_score'))
txt=open(B+'elf/theory_log.json').read()+open(B+'elf/LOOP_STATE.md').read()+open(B+'elf/PHASE10_REPORT.md').read()
for s in ['204,539','204539','181,969','181969','33,135','33135','4.80','2.73','40,320','40320','12,348','12348','3.25','35,809','35809','2.900','1,249','1249','111,0','2.4313','2.2986','2.7377','2.5028','2.217','2.8793','2.4531','43.41','22.77','27.16','7.76','3.80','8.43','7.95','125,103','125103','122,358','122358','2,135','1.04','85 doub','~85','6–20','249','558','71.47','75.92','0/12','36 runs','124,493','124493']:
    print(repr(s), s in txt, end='; ')
