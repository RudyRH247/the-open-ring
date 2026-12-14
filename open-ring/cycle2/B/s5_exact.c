// Exact exhaustive optimum for S5 = {3,5,7,9,15,21,25,27,33,35,45}, L=51975, via CRT reduction (see results.md).
// Z_51975 = Z_27 x Z_25 x Z_7 x Z_11. Modulus 33 is the only one touching the prime 11.
// covered = 51975 - 11*|U0| + |U0 cap {u%3==s}|, U0 = points of Z_4725=Z_27xZ_25xZ_7 not covered by the 10 moduli other than 33,
// s = (residue of 33) mod 3 ; residue of 33 mod 11 is free (any value gives the same count).
// Moduli 3,9,5,7,15,21,35,45 depend only on cell (u9=x%9, v5=x%5, w=x%7) (315 cells, 15 points each).
// Moduli 27 (u=c) and 25 (v=d) are optimised exactly given the other 8: only c%9 and d%5 matter.
// Translation symmetry fixed: a3=0, a5=0, a7=0 (translations by t mod 3, 5, 7 independent by CRT; objective incl. s is translation invariant).
// Everything else enumerated exhaustively: 9*15*21*35*45*3 = 13,395,375 combos x 45 (c9,d5).
// Mode "eval": read residues (a3 a5 a7 a9 a15 a21 a25 a27 a33 a35 a45) per line from stdin, print covered count via direct (unreduced-in-8-moduli) Z_4725 formula.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <string.h>
typedef unsigned long long u64;
typedef struct {u64 w[5];} B;
static inline B bor(B a,B b){B r;for(int i=0;i<5;i++)r.w[i]=a.w[i]|b.w[i];return r;}
static inline void setb(B*b,int i){b->w[i>>6]|=1ULL<<(i&63);}
static inline int getb(const B*b,int i){return (b->w[i>>6]>>(i&63))&1;}
static inline int cell(int u9,int v5,int w){return (u9*5+v5)*7+w;}
// kind: 0 u%3==p ; 1 v==q ; 2 w==r ; 3 u==a ; 4 u%3==p&&v==q ; 5 u%3==p&&w==r ; 6 v==q&&w==r ; 7 u==b&&v==q
static B mk(int kind,int x,int y){B b;memset(&b,0,sizeof b);
 for(int u=0;u<9;u++)for(int v=0;v<5;v++)for(int w=0;w<7;w++){int ok=0;
  switch(kind){case 0:ok=(u%3==x);break;case 1:ok=(v==x);break;case 2:ok=(w==x);break;case 3:ok=(u==x);break;
   case 4:ok=(u%3==x&&v==y);break;case 5:ok=(u%3==x&&w==y);break;case 6:ok=(v==x&&w==y);break;case 7:ok=(u==x&&v==y);break;}
  if(ok)setb(&b,cell(u,v,w));}
 return b;}
static long long best_given(const B*cov,int s,int*bc,int*bd){
  int rowU[9]={0},colU[5]={0},colUs[5]={0},Ucells=0,UCs=0;
  for(int u=0;u<9;u++)for(int v=0;v<5;v++)for(int w=0;w<7;w++) if(!getb(cov,cell(u,v,w))){
    Ucells++;rowU[u]++;colU[v]++; if(u%3==s){colUs[v]++;UCs++;}}
  long long bestv=-1;
  for(int c=0;c<9;c++)for(int d=0;d<5;d++){
    int ovl=0;for(int w=0;w<7;w++) if(!getb(cov,cell(c,d,w))) ovl++;
    long long U0=15LL*Ucells-5LL*rowU[c]-3LL*colU[d]+ovl;
    long long U0s=15LL*UCs-3LL*colUs[d]; if(c%3==s) U0s+= -5LL*rowU[c]+ovl;
    long long val=51975-11*U0+U0s;
    if(val>bestv){bestv=val;*bc=c;*bd=d;}
  }
  return bestv;
}
int main(int argc,char**argv){
  if(argc>1&&strcmp(argv[1],"eval")==0){
    int a3,a5,a7,a9,a15,a21,a25,a27,a33,a35,a45;
    while(scanf("%d %d %d %d %d %d %d %d %d %d %d",&a3,&a5,&a7,&a9,&a15,&a21,&a25,&a27,&a33,&a35,&a45)==11){
      long long U0=0,U0s=0;int s=a33%3;
      for(int x=0;x<4725;x++){
        int c=(x%3==a3)||(x%5==a5)||(x%7==a7)||(x%9==a9)||(x%15==a15)||(x%21==a21)||(x%25==a25)||(x%27==a27)||(x%35==a35)||(x%45==a45);
        if(!c){U0++; if(x%3==s)U0s++;}
      }
      printf("%lld\n",51975-11*U0+U0s);
    }
    return 0;
  }
  if(argc>1&&strcmp(argv[1],"check")==0){
    // validate best_given()+masks against direct Z_4725 formula maximised over ALL a27 (27) and a25 (25), random other residues, a3=a5=a7=0 and also random a3,a5,a7 (via translation test skipped)
    srand(12345);int bad=0;
    for(int t=0;t<40;t++){
      int a9=rand()%9,a15=rand()%15,a21=rand()%21,a35=rand()%35,a45=rand()%45,s=rand()%3;
      B x=bor(bor(bor(mk(0,0,0),mk(1,0,0)),mk(2,0,0)),bor(bor(mk(3,a9,0),mk(4,a15%3,a15%5)),bor(bor(mk(5,a21%3,a21%7),mk(6,a35%5,a35%7)),mk(7,a45%9,a45%5))));
      int c,d;long long v=best_given(&x,s,&c,&d);
      long long bestd=-1;
      for(int a27=0;a27<27;a27++)for(int a25=0;a25<25;a25++){
        long long U0=0,U0s=0;
        for(int z=0;z<4725;z++){
          int cv=(z%3==0)||(z%5==0)||(z%7==0)||(z%9==a9)||(z%15==a15)||(z%21==a21)||(z%25==a25)||(z%27==a27)||(z%35==a35)||(z%45==a45);
          if(!cv){U0++;if(z%3==s)U0s++;}}
        long long val=51975-11*U0+U0s; if(val>bestd)bestd=val;}
      if(v!=bestd){bad++;printf("MISMATCH case %d: best_given=%lld direct=%lld\n",t,v,bestd);}
    }
    printf("check done, mismatches=%d of 40\n",bad);return 0;}
  B m9[9],m15[15],m21[21],m35[35],m45[45];
  B base=bor(bor(mk(0,0,0),mk(1,0,0)),mk(2,0,0));
  for(int a=0;a<9;a++)m9[a]=mk(3,a,0);
  for(int a=0;a<15;a++)m15[a]=mk(4,a%3,a%5);
  for(int a=0;a<21;a++)m21[a]=mk(5,a%3,a%7);
  for(int a=0;a<35;a++)m35[a]=mk(6,a%5,a%7);
  for(int a=0;a<45;a++)m45[a]=mk(7,a%9,a%5);
  long long best=-1,nbest=0,total=0;int ba[5]={0};int bc=0,bd=0,bs=0;
  for(int a9=0;a9<9;a9++){B x1=bor(base,m9[a9]);
   for(int a15=0;a15<15;a15++){B x2=bor(x1,m15[a15]);
    for(int a21=0;a21<21;a21++){B x3=bor(x2,m21[a21]);
     for(int a35=0;a35<35;a35++){B x4=bor(x3,m35[a35]);
      for(int a45=0;a45<45;a45++){B x5=bor(x4,m45[a45]);
       for(int s=0;s<3;s++){int c=0,d=0;long long v=best_given(&x5,s,&c,&d);total++;
         if(v>best){best=v;nbest=1;ba[0]=a9;ba[1]=a15;ba[2]=a21;ba[3]=a35;ba[4]=a45;bc=c;bd=d;bs=s;}
         else if(v==best)nbest++;
       }}}}}}
  printf("TOTAL_COMBOS %lld\nBEST %lld\nCOMBOS_ACHIEVING_BEST_(with a3=a5=a7=0 fix) %lld\n",total,best,nbest);
  printf("CERT a3=0 a5=0 a7=0 a9=%d a15=%d a21=%d a35=%d a45=%d s=%d c9=%d d5=%d\n",ba[0],ba[1],ba[2],ba[3],ba[4],bs,bc,bd);
  return 0;
}
