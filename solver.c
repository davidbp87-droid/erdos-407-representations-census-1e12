
#include <stdio.h>
#include <stdlib.h>
int cmp(const void*a,const void*b){unsigned long long x=*(unsigned long long*)a,y=*(unsigned long long*)b;return x<y?-1:x>y;}
int main(int argc,char**argv){unsigned long long X=argc>1?strtoull(argv[1],0,10):1000000000000ULL;
unsigned long long p2[64],p3[64],mix[4096];int n2=0,n3=0,nm=0;
for(unsigned long long v=1;v<=X;v*=2)p2[n2++]=v;
for(unsigned long long v=1;v<=X;v*=3)p3[n3++]=v;
for(int i=0;i<n2;i++)for(int j=0;j<n3;j++)if(p2[i]<=X/p3[j])mix[nm++]=p2[i]*p3[j];
unsigned long long*sums=malloc((size_t)n2*n3*nm*8);size_t c=0;
for(int i=0;i<n2;i++)for(int j=0;j<n3;j++){unsigned long long s=p2[i]+p3[j];if(s>=X)continue;
 for(int k=0;k<nm;k++)if(mix[k]<=X-s)sums[c++]=s+mix[k];}
qsort(sums,c,8,cmp);
FILE*f=fopen("summary.txt","w");fprintf(f,"X=%llu\ntriples=%zu\n",X,c);
printf("n,w\n");long long distinct=0;
for(size_t i=0;i<c;){size_t j=i;while(j<c&&sums[j]==sums[i])j++;distinct++;
 if(j-i>=2)printf("%llu,%zu\n",sums[i],j-i);i=j;}
fprintf(f,"distinct=%lld\n",distinct);fclose(f);return 0;}
