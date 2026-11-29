// identity on a x b grid: e = stab(6 - stab(6)); prints end-zone width (first all-2 column)
// usage: rect a b [out.u8]
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <time.h>
typedef int32_t I;
static void stab(I*z,int R,int C){
  int64_t N=(int64_t)R*C,head=0,cnt=0; I*q=malloc(sizeof(I)*N); uint8_t*inq=calloc(N,1);
  for(int64_t i=0;i<N;i++) if(z[i]>=4){q[(head+cnt)%N]=i;cnt++;inq[i]=1;}
  while(cnt){I i=q[head];head++;if(head==N)head=0;cnt--;inq[i]=0;I t=z[i]>>2;if(t<=0)continue;
    z[i]-=4*t;int r=i/C,c=i%C;I nb[4];int k=0;
    if(r>0)nb[k++]=i-C; if(r<R-1)nb[k++]=i+C; if(c>0)nb[k++]=i-1; if(c<C-1)nb[k++]=i+1;
    for(int j=0;j<k;j++){I v=nb[j];z[v]+=t;if(z[v]>=4&&!inq[v]){inq[v]=1;q[(head+cnt)%N]=v;cnt++;}}}
  free(q);free(inq);}
int main(int argc,char**argv){int a=atoi(argv[1]),b=atoi(argv[2]);int64_t N=(int64_t)a*b;
  clock_t t0=clock(); I*z=malloc(sizeof(I)*N);for(int64_t i=0;i<N;i++)z[i]=6;stab(z,a,b);
  for(int64_t i=0;i<N;i++)z[i]=6-z[i];stab(z,a,b);
  int w=-1,w2=-1;for(int j=0;j<b;j++){int ok=1;for(int i=0;i<a;i++)if(z[(int64_t)i*b+j]!=2){ok=0;break;}if(ok){if(w<0)w=j;w2=j;}}
  printf("%d %d w=%d last2col=%d w/a=%.5f 11a/16=%.3f secs=%.1f\n",a,b,w,w2,(double)w/a,11.0*a/16,(double)(clock()-t0)/CLOCKS_PER_SEC);
  if(argc>3){FILE*f=fopen(argv[3],"wb");for(int64_t i=0;i<N;i++)fputc(z[i],f);fclose(f);}
  return 0;}
