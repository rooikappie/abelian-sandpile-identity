// Independent full-domain check of a qs result: rebuild the full a x b identity e and potential v
// from the quarter files by reflection; verify 0<=e<=3, e == L v exactly (Dirichlet Laplacian, full grid),
// and the burning test on the full grid (add beta, stabilize with a plain FIFO, every site topples once
// and the configuration returns to e). Prints first all-2 column from both ends.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){ char fn[512]; int a,b;
  snprintf(fn,sizeof fn,"%s.q",argv[1]); FILE*f=fopen(fn,"rb"); if(fread(&a,4,1,f)!=1||fread(&b,4,1,f)!=1) return 1;
  int R=a/2,C=b/2; int64_t Nq=(int64_t)R*C, N=(int64_t)a*b;
  int32_t*vq=malloc(4*Nq); if(fread(vq,4,Nq,f)!=(size_t)Nq) return 1; fclose(f);
  snprintf(fn,sizeof fn,"%s.e",argv[1]); f=fopen(fn,"rb"); uint8_t*eq=malloc(Nq); if(fread(eq,1,Nq,f)!=(size_t)Nq) return 1; fclose(f);
  int32_t*v=malloc(4*N); uint8_t*e=malloc(N);
  for(int i=0;i<a;i++){int qi=i<R?i:a-1-i; for(int j=0;j<b;j++){int qj=j<C?j:b-1-j; v[(int64_t)i*b+j]=vq[(int64_t)qi*C+qj]; e[(int64_t)i*b+j]=eq[(int64_t)qi*C+qj];}}
  free(vq); free(eq);
  int64_t bad=0;
  for(int i=0;i<a;i++)for(int j=0;j<b;j++){int64_t k=(int64_t)i*b+j; int64_t s=4LL*v[k]-(i>0?v[k-b]:0)-(i<a-1?v[k+b]:0)-(j>0?v[k-1]:0)-(j<b-1?v[k+1]:0);
    if(s!=e[k]||e[k]>3) bad++;}
  free(v);
  int32_t*z=malloc(4*N); uint8_t*cnt=calloc(N,1); int32_t*q=malloc(4*N); uint8_t*inq=calloc(N,1); int64_t head=0,c=0;
  for(int i=0;i<a;i++)for(int j=0;j<b;j++){int64_t k=(int64_t)i*b+j; z[k]=e[k]+(i==0)+(i==a-1)+(j==0)+(j==b-1); if(z[k]>=4){q[c++]=k;inq[k]=1;}}
  int64_t multi=0;
  while(c){int64_t k=q[head];head++;if(head==N)head=0;c--;inq[k]=0; if(z[k]<4)continue; z[k]-=4; if(cnt[k]<255)cnt[k]++; if(cnt[k]>1)multi++;
    int i=k/b,j=k%b; int64_t nb[4];int m=0; if(i>0)nb[m++]=k-b; if(i<a-1)nb[m++]=k+b; if(j>0)nb[m++]=k-1; if(j<b-1)nb[m++]=k+1;
    for(int r=0;r<m;r++){int64_t u=nb[r]; z[u]++; if(z[u]>=4&&!inq[u]){int64_t p=head+c; if(p>=N)p-=N; q[p]=u;c++;inq[u]=1;}}
    if(z[k]>=4&&!inq[k]){int64_t p=head+c; if(p>=N)p-=N; q[p]=k;c++;inq[k]=1;}}
  int64_t notonce=0,diff=0; for(int64_t k=0;k<N;k++){ if(cnt[k]!=1) notonce++; if(z[k]!=e[k]) diff++; }
  int w=-1,w2=-1; for(int j=0;j<b&&w<0;j++){int ok=1;for(int i=0;i<a;i++) if(e[(int64_t)i*b+j]!=2){ok=0;break;} if(ok)w=j;}
  for(int j=b-1;j>=0&&w2<0;j--){int ok=1;for(int i=0;i<a;i++) if(e[(int64_t)i*b+j]!=2){ok=0;break;} if(ok)w2=b-1-j;}
  printf("%s a=%d b=%d: L v==e & stable: %s (bad %lld); burning: sites not toppling exactly once %lld, final!=e %lld => %s; w(left)=%d w(right)=%d\n",
    argv[1],a,b,bad?"FAIL":"ok",(long long)bad,(long long)notonce,(long long)diff,(!bad&&!notonce&&!diff)?"IDENTITY CERTIFIED":"FAIL",w,w2);
  return 0;}
