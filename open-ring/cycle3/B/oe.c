// Observer Engine re-simulation (Producer B). See choices.md.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
#define N 200
#define D 4
#define M (N*D)
typedef struct { uint64_t s[4]; } rng_t;
static uint64_t splitmix(uint64_t *x){ uint64_t z=(*x+=0x9e3779b97f4a7c15ULL); z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL; z=(z^(z>>27))*0x94d049bb133111ebULL; return z^(z>>31);}
static void seed(rng_t*r,uint64_t x){ for(int i=0;i<4;i++) r->s[i]=splitmix(&x);}
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static uint64_t nxt(rng_t*r){ uint64_t *s=r->s; uint64_t res=rotl(s[1]*5,7)*9; uint64_t t=s[1]<<17; s[2]^=s[0]; s[3]^=s[1]; s[1]^=s[2]; s[0]^=s[3]; s[2]^=t; s[3]=rotl(s[3],45); return res;}
static double unif(rng_t*r){ return (nxt(r)>>11)*(1.0/9007199254740992.0);}
static double gauss(rng_t*r){ double u=unif(r); double v=unif(r); if(u<1e-300)u=1e-300; return sqrt(-2*log(u))*cos(2*M_PI*v);}
static double wrap(double x){ x=fmod(x+M_PI,2*M_PI); if(x<0)x+=2*M_PI; return x-M_PI;}
static int eu[M], ev[M]; // directed edges: eu->ev
static int build_graph(rng_t*r){
  for(;;){
    int stubs[M]; for(int i=0;i<M;i++) stubs[i]=i/D;
    for(int i=M-1;i>0;i--){ int j=nxt(r)%(i+1); int t=stubs[i];stubs[i]=stubs[j];stubs[j]=t; }
    static char adj[N][N]; memset(adj,0,sizeof adj); int ok=1;
    for(int k=0;k<M;k+=2){ int a=stubs[k],b=stubs[k+1]; if(a==b||adj[a][b]){ok=0;break;} adj[a][b]=adj[b][a]=1; }
    if(!ok) continue;
    int m=0; for(int a=0;a<N;a++)for(int b=0;b<N;b++) if(adj[a][b]){eu[m]=a;ev[m]=b;m++;}
    return m;
  }
}
static double Rof(double*th){ double c=0,s=0; for(int i=0;i<N;i++){c+=cos(th[i]);s+=sin(th[i]);} return sqrt(c*c+s*s)/N; }
static int find(int*p,int x){ while(p[x]!=x){p[x]=p[p[x]];x=p[x];} return x;}
static double comp(double*th){ int p[N],sz[N]; for(int i=0;i<N;i++){p[i]=i;sz[i]=1;}
  for(int e=0;e<M;e++){ if(fabs(wrap(th[eu[e]]-th[ev[e]]))<0.01){ int a=find(p,eu[e]),b=find(p,ev[e]); if(a!=b){p[a]=b;sz[b]+=sz[a];} } }
  int mx=0; for(int i=0;i<N;i++) if(p[i]==i&&sz[i]>mx) mx=sz[i]; return (double)mx/N; }
int main(int argc,char**argv){
  // args: seed T sigma delta(-1 = control) kappa
  uint64_t sd=atoll(argv[1]); long T=atol(argv[2]); double sigma=atof(argv[3]); double delta=atof(argv[4]); double kappa=atof(argv[5]);
  const double gamma_=0.9, smin=0.01;
  rng_t rg,ri,rn; seed(&rg,sd*1000003ULL+11); seed(&ri,sd*7919ULL+1); seed(&rn,sd*104729ULL+7+(uint64_t)(delta*1000+5));
  build_graph(&rg);
  double th[N],mu[M],s[M];
  for(int i=0;i<N;i++) th[i]=unif(&rg)*2*M_PI;
  // initial models from the graph stream (identical across conditions)
  for(int e=0;e<M;e++){ mu[e]=th[ev[e]]+sigma*gauss(&rg); s[e]=sigma; }
  long pass=0,fail=0;
  for(long t=0;t<T;t++){
    int e=nxt(&ri)%M; int i=eu[e], j=ev[e];
    if(delta<0){ // control
      double yi=th[j]+sigma*gauss(&rn), yj=th[i]+sigma*gauss(&rn);
      double di=wrap(yi-th[i]), dj=wrap(yj-th[j]);
      th[i]+=kappa*di; th[j]+=kappa*dj;
    } else {
      double pred=mu[e]+s[e]*gauss(&rn);
      if(fabs(wrap(pred-th[j]))<=delta){ double d=wrap(th[j]-th[i]); th[i]+=kappa*d; th[j]-=kappa*d; mu[e]=th[j]; pass++; }
      else { mu[e]=th[j]; s[e]=fmax(smin,gamma_*s[e]); fail++; }
    }
  }
  printf("{\"seed\":%llu,\"T\":%ld,\"sigma\":%g,\"delta\":%g,\"R\":%.9f,\"comp\":%.6f,\"pass\":%ld,\"fail\":%ld}\n",(unsigned long long)sd,T,sigma,delta,Rof(th),comp(th),pass,fail);
  return 0; }
