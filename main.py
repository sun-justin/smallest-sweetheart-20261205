import json,os,re
M=dict(zip('hap sad tir anx ang exc lon bor'.split(),'yay hug nap safe vent hype alone game'.split()))
W=re.compile(r'\w+').findall
I,O=[os.getenv('MAKEFUN_'+x+'_DIR','/'+x.lower())for x in['INPUT','OUTPUT']]
os.makedirs(O,exist_ok=1)
for f in os.listdir(I):
 if'.in'in f:
  n,m,h,g=json.load(open(I+'/'+f)).values()
  w={y.lower()for y in W(g)if y[2:]}
  v=sorted({y for y in W(g)if y[0].isupper()})
  r=[]
  for x in h:
   if x[0]=='u':
    t=W(x[6:])
    if set(map(str.lower,t))&w:r+=[y for y in t if y[0].isupper()and y not in r]
  s=' '.join(['oh',n,M[m[:3]],'again.']+r)
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':s,'remember':v})+'\n')
