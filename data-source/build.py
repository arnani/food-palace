import pandas as pd,json,math,re
d=pd.read_csv('/tmp/pf/x/pyfooda/data/fooddata.csv',low_memory=False)
pr={'sr_legacy_food':0,'foundation_food':1,'survey_fndds_food':2}
g=d[d.data_type.isin(pr)&d.foodName.notna()].copy()
g['p']=g.data_type.map(pr); g=g.sort_values(['p','number_of_nutrients'],ascending=[True,False]).drop_duplicates('foodName')
g['Sug']=g['Total Sugars'].fillna(g['Sugars, Total']); g['Fib']=g['Fiber'].fillna(g['Fiber (AOAC 2011.25)'])
C=['Energy','Protein','Carbohydrate','Fib','Sug','Total fat','Fatty acids, total saturated','Cholesterol','Vitamin A, RAE','Thiamin','Riboflavin','Niacin','Pantothenic acid','Vitamin B-6','Folate, total','Vitamin B-12','Vitamin C','Vitamin D (D2 + D3)','Vitamin E','Vitamin K1','Choline','Calcium','Iron','Magnesium','Phosphorus','Potassium','Sodium','Zinc','Copper','Manganese','Selenium']
T={'sr_legacy_food':'SR Legacy','foundation_food':'Foundation Foods','survey_fndds_food':'FNDDS'}
def r(x):
  if pd.isna(x): return None
  x=max(0,float(x)); 
  if x==0: return 0
  y=round(x,3-1-math.floor(math.log10(x))+1); return int(y) if y==int(y) else y
ix=g.set_index('foodName')
def vals(n): return [r(x) for x in ix.loc[n,C]]
fix=dict(l.rstrip('\n').split('=',1) for l in open('/tmp/work/fix.txt'))
out=[];used=set()
for l in open('/tmp/work/curated.txt'):
  n,a,u,p=l.rstrip('\n').split('|')
  s=fix.get(n,u); fill=None
  if '+' in s: s,fill=s.split('+')
  if fill and fill not in ix.index: print('nofill',fill); fill=None
  v=vals(s); src=f'{s} ({T[ix.loc[s,"data_type"]]})'
  if fill:
    f=vals(fill); m=sum(1 for x,y in zip(v,f) if x is None and y is not None); v=[y if x is None else x for x,y in zip(v,f)]
    src+=f'; {m} gaps filled from {fill}'
  un={k:float(w) for k,w in (z.rsplit(' ',1) for z in p.split(',') if z)}
  pw=ix.loc[s,'portion_gram_weight']
  miss=[C[i] for i,x in enumerate(v) if x is None]
  if v[0] is None: print('NOENERGY',n)
  if len(miss)>2: print('gaps',n,len(miss),miss[:12])
  if len([1 for x in un if x in('cup','tsp','tbsp')])>1 and 'cup' in un: print('multi',n)
  if not pd.isna(pw) and un and min(abs(pw-w*k)/pw for w in un.values() for k in(1,.5,1/16,1/48,3,2,.0625*2))>.12: print('weight?',n,un,pw)
  out.append(dict(n=n,a=[x for x in a.split(',') if x],s=src,u=un,v=v)); used.add(s)
N=len(out); cur={x['n'].lower() for x in out}
for n,row in ix.iterrows():
  if n in used or pd.isna(row.Energy) or n.lower() in cur: continue
  out.append(dict(n=n,s=T[row.data_type],v=[r(x) for x in row[C]]))
open('/mnt/project-files/food-palace/foods.json','w').write('[\n'+',\n'.join(json.dumps(x,separators=(',',':'),ensure_ascii=False) for x in out)+'\n]\n')
print(N,len(out))
# independent check
t={x['name']:x for x in json.load(open('/tmp/tempo/package/data/tempolife-foods.json')) if x['source']=='usda_sr_legacy'}
b=[];k=0
for n in t:
  if n in ix.index and ix.loc[n,'data_type']=='sr_legacy_food':
    k+=1
    for c,q in (('Energy','kcal_per_100g'),('Protein','protein_g'),('Carbohydrate','carbs_g'),('Total fat','fat_g')):
      x,y=ix.loc[n,c],t[n][q]
      if y is not None and abs(x-y)>max(1.5 if c!='Energy' else 8,.05*y): b.append((n,c,round(x,1),y))
print('compared',k,'mismatches',len(b),b[:15])
for n in ['Spinach, raw','Nuts, almonds','Egg, whole, raw, fresh']: print(n,dict(zip(C,vals(n))))
