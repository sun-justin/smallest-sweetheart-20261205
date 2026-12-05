import json,os,re
F=re.compile(r'\w+').findall
D=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug nap safe vent hype alone game'.split()))
I,O=(os.getenv('MAKEFUN_'+k+'_DIR','/'+k.lower())for k in('INPUT','OUTPUT'))
os.makedirs(O,exist_ok=1)
for f in os.listdir(I):
 if'.in'in f:
  c=json.load(open(I+'/'+f))
  g=c['message']
  w={t.lower()for t in F(g)if t[2:]}
  v=sorted({t for t in F(g)if t[0].isupper()})
  r=[]
  for x in c['history']:
   if x[0]=='u':
    t=F(x[6:])
    if {y.lower()for y in t}&w:
     for y in t:
      if y[0].isupper()and y not in r:r.append(y)
  s=' '.join(['oh',c['name'],D[c['mood']],'again.']+r)
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':s,'remember':v})+'\n')
