// Sandpile identity on an L-shaped domain: N x N square with the top-right N/2 x N/2 quadrant
// removed (rows 0..N/2-1, cols N/2..N-1). Sink = everything outside.
// Method: z = L w0 (class 0) from a warm start w0 (scaled bilinear interpolation of a smaller
// certified potential, or w0 = 0), bidirectional relaxation to a stable z (z>>2 topplings,
// both signs), then burning rounds z += beta, stabilize, until one round topples every site
// exactly once (burning test) => z recurrent, stable, class 0 => z = identity. Tracks w with z = L w.
// usage: lsand N outprefix [seedprefix Ns]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
typedef int32_t I;
static int N; static uint8_t *M; static I *z,*w; static uint8_t *beta;
#define IN(i,j) ((i)>=0&&(i)<N&&(j)>=0&&(j)<N&&M[(long)(i)*N+(j)])
int main(int argc,char**argv){
  N=atoi(argv[1]); char*out=argv[2]; long NN=(long)N*N;
  M=calloc(NN,1); z=calloc(NN,4); w=calloc(NN,4); beta=calloc(NN,1);
  long cells=0;
  for(int i=0;i<N;i++)for(int j=0;j<N;j++){ {int t=N/3; M[(long)i*N+j]=getenv("PLUS")?!((i<t||i>=N-t)&&(j<t||j>=N-t)):getenv("SQ")?1:!(i<N/2&&j>=N/2);} cells+=M[(long)i*N+j]; }
  for(int i=0;i<N;i++)for(int j=0;j<N;j++) if(M[(long)i*N+j]) beta[(long)i*N+j]=!IN(i-1,j)+!IN(i+1,j)+!IN(i,j-1)+!IN(i,j+1);
  if(argc>4){ // seed
    int Ns=atoi(argv[4]); char fn[512]; sprintf(fn,"%s.w",argv[3]); FILE*f=fopen(fn,"rb");
    int P=Ns+2; double*ws=calloc((long)P*P,8); I*tmp=malloc((long)Ns*Ns*4);
    if(fread(tmp,4,(long)Ns*Ns,f)!=(size_t)Ns*Ns){fprintf(stderr,"seed read\n");return 1;} fclose(f);
    for(int i=0;i<Ns;i++)for(int j=0;j<Ns;j++) ws[(long)(i+1)*P+j+1]=tmp[(long)i*Ns+j];
    double r=(double)(N+1)/(Ns+1);
    for(int i=0;i<N;i++)for(int j=0;j<N;j++) if(M[(long)i*N+j]){
      double a=(i+1)/r, b=(j+1)/r; int ia=(int)a, ib=(int)b; double fa=a-ia, fb=b-ib;
      if(ia>Ns){ia=Ns;fa=1;} if(ib>Ns){ib=Ns;fb=1;}
      double v=(1-fa)*(1-fb)*ws[(long)ia*P+ib]+(1-fa)*fb*ws[(long)ia*P+ib+1]+fa*(1-fb)*ws[(long)(ia+1)*P+ib]+fa*fb*ws[(long)(ia+1)*P+ib+1];
      w[(long)i*N+j]=(I)floor(v*r*r+0.5);
    }
    free(ws); free(tmp);
  }
  for(int i=0;i<N;i++)for(int j=0;j<N;j++) if(M[(long)i*N+j]){ long p=(long)i*N+j; I s=4*w[p];
    if(IN(i-1,j))s-=w[p-N]; if(IN(i+1,j))s-=w[p+N]; if(IN(i,j-1))s-=w[p-1]; if(IN(i,j+1))s-=w[p+1]; z[p]=s; }
  // bidirectional relaxation
  long sw=0; int act=1;
  while(act){ act=0; int fwd=!(sw&1);
    for(int ii=0;ii<N;ii++){ int i=fwd?ii:N-1-ii;
      for(int jj=0;jj<N;jj++){ int j=fwd?jj:N-1-jj; long p=(long)i*N+j; if(!M[p])continue;
        I q=z[p]>>2; if(q){ act=1; z[p]-=4*q; w[p]-=q;
          if(IN(i-1,j))z[p-N]+=q; if(IN(i+1,j))z[p+N]+=q; if(IN(i,j-1))z[p-1]+=q; if(IN(i,j+1))z[p+1]+=q; } } }
    sw++; }
  fprintf(stderr,"N=%d cells=%ld relax sweeps=%ld\n",N,cells,sw);
  // burning rounds with a stack
  long *st=malloc(NN*sizeof(long)); uint8_t*cnt=calloc(NN,1); long rounds=0;
  for(;;){
    long sp=0, tops=0; memset(cnt,0,NN);
    for(long p=0;p<NN;p++) if(M[p]){ z[p]+=beta[p]; w[p]+=1; if(z[p]>=4) st[sp++]=p; }
    while(sp){ long p=st[--sp]; if(z[p]<4)continue; I q=z[p]>>2; z[p]-=4*q; w[p]-=q; tops+=q; if(cnt[p]+q>255){fprintf(stderr,"cnt overflow\n");return 2;} cnt[p]+=q;
      int i=p/N,j=p%N;
      if(IN(i-1,j)){z[p-N]+=q; if(z[p-N]>=4)st[sp++]=p-N;}
      if(IN(i+1,j)){z[p+N]+=q; if(z[p+N]>=4)st[sp++]=p+N;}
      if(IN(i,j-1)){z[p-1]+=q; if(z[p-1]>=4)st[sp++]=p-1;}
      if(IN(i,j+1)){z[p+1]+=q; if(z[p+1]>=4)st[sp++]=p+1;} }
    rounds++;
    int all1=(tops==cells); if(all1){ for(long p=0;p<NN;p++) if(M[p]&&cnt[p]!=1){all1=0;break;} }
    if(rounds%200==0) fprintf(stderr,"round %ld tops %ld/%ld\n",rounds,tops,cells);
    if(all1) break;
  }
  // exact check e = L w, 0<=e<=3
  long bad=0; for(int i=0;i<N;i++)for(int j=0;j<N;j++) if(M[(long)i*N+j]){ long p=(long)i*N+j; long s=4L*w[p];
    if(IN(i-1,j))s-=w[p-N]; if(IN(i+1,j))s-=w[p+N]; if(IN(i,j-1))s-=w[p-1]; if(IN(i,j+1))s-=w[p+1]; if(s!=z[p]||z[p]<0||z[p]>3)bad++; }
  fprintf(stderr,"N=%d burning rounds=%ld (last round passed burning test) Lw=e mismatches=%ld\n",N,rounds,bad);
  printf("%d %ld %ld %ld\n",N,sw,rounds,bad);
  char fn[512]; sprintf(fn,"%s.w",out); FILE*f=fopen(fn,"wb"); fwrite(w,4,NN,f); fclose(f);
  uint8_t*e=malloc(NN); for(long p=0;p<NN;p++) e[p]=M[p]?(uint8_t)z[p]:255; sprintf(fn,"%s.e",out); f=fopen(fn,"wb"); fwrite(e,1,NN,f); fclose(f);
  return bad?3:0;
}
