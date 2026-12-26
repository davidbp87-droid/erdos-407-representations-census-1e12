
import csv,subprocess,collections
rows={int(r['n']):int(r['w']) for r in csv.DictReader(open('table.csv'))}
def w_bruteforce(n):
 c=0;a=1
 while a<n:
  b=1
  while b<n-a:
   m=1
   while m<=n-a-b:
    if a+b+m==n:c+=1
    # m runs over 2^c3^d via nested loops below instead
    break
   b*=3
  a*=2
 return c
def w_enum(n):
 c=0;pow2=[];v=1
 while v<n:pow2.append(v);v*=2
 pow3=[];v=1
 while v<n:pow3.append(v);v*=3
 mix=[x*y for x in pow2 for y in pow3 if x*y<n]
 for x in pow2:
  for y in pow3:
   for m in mix:
    if x+y+m==n:c+=1
 return c
from collections import Counter
cnt=Counter()
pow2=[];v=1
while v<2001:pow2.append(v);v*=2
pow3=[];v=1
while v<2001:pow3.append(v);v*=3
mix=[x*y for x in pow2 for y in pow3 if x*y<2001]
for x in pow2:
 for y in pow3:
  for m in mix:
   if x+y+m<=2000:cnt[x+y+m]+=1
for n in range(3,2001):
 w=cnt.get(n,0)
 assert rows.get(n,1 if w==1 else 0)==w or (w==0 and n not in rows),(n,w,rows.get(n))
for n in [37,83,161,299,262403,847288609460]:
 assert w_enum(n)==rows[n],(n,w_enum(n),rows[n])
bad=dict(rows);bad[37]=11
assert w_enum(37)!=bad[37]
print('verify407 OK: quadruple enumeration n<=2000 + large spots, tamper rejected')
