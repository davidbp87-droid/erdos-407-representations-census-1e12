
import csv,json,collections
summ=dict(l.strip().split('=') for l in open('summary.txt'))
rows=[(int(r['n']),int(r['w'])) for r in csv.DictReader(open('table.csv'))]
dist=collections.Counter(w for n,w in rows)
dist[1]=int(summ['distinct'])-len(rows)
mw=max(w for n,w in rows)
res=dict(X=int(summ['X']),triples=int(summ['triples']),distinct=int(summ['distinct']),
 distribution=dict(sorted(dist.items())),max_w=mw,
 argmax=[n for n,w in rows if w==mw],
 largest_w_ge={str(t):max(n for n,w in rows if w>=t) for t in range(5,13)},
 count_w_ge_5=sum(1 for n,w in rows if w>=5))
json.dump(res,open('results.json','w'),indent=1);print(res)
