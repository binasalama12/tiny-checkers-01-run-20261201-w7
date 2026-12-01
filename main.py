import os,json,urllib.request as u
BUD=10000
N=0
TT={}
K={}
class O(Exception):pass
def fr(i):
 r=i//4
 return (i%4)*2+r%2,r
def ix(f,r):return r*4+(f-r%2)//2
def os_(s):return 3 if s==1 else 1
def caps(b,i,s,h):
 f,r=fr(i);z=b[i];k=z%2==0;R=[]
 D=[(1,1),(-1,1),(1,-1),(-1,-1)] if k else [(1,1),(-1,1)] if s==1 else [(1,-1),(-1,-1)]
 for a,c in D:
  x,y=f+a,r+c;X,Y=f+2*a,r+2*c
  if 0<=X<8 and 0<=Y<8:
   j=ix(x,y);n=ix(X,Y);q=b[j]
   if q and (q<3)!=(s==1) and b[n]==0:
    b[i]=0;b[j]=0;b[n]=z
    if not k and Y==(7 if s==1 else 0):R.append(h+[n])
    else:
     t=caps(b,n,s,h+[n])
     R+=t if t else [h+[n]]
    b[i]=z;b[j]=q;b[n]=0
 return R
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s==1):c+=caps(b,i,s,[i])
 if c:return c
 q=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s==1):
   f,r=fr(i);k=p%2==0
   D=[(1,1),(-1,1),(1,-1),(-1,-1)] if k else [(1,1),(-1,1)] if s==1 else [(1,-1),(-1,-1)]
   for a,d in D:
    x,y=f+a,r+d
    if 0<=x<8 and 0<=y<8 and b[ix(x,y)]==0:q.append([i,ix(x,y)])
 return q
def ap(b,m):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,c in zip(m,m[1:]):
  fa,ra=fr(a);fc,rc=fr(c)
  if abs(fc-fa)==2:n[ix((fa+fc)//2,(ra+rc)//2)]=0
 f,r=fr(m[-1])
 if p&1 and r==(7 if p<3 else 0):p+=1
 n[m[-1]]=p
 return n
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if not p:continue
  n+=1;v=100 if p&1 else 130;f,r=fr(i)
  if p&1:
   v+=(r if p<3 else 7-r)*6
   if r==(0 if p<3 else 7):v+=5
  else:v+=7-abs(f-3)-abs(r-3)
  t+=v if p<3 else -v
 if n<16:t=t*3//2
 t+=(len(gen(b,s))-len(gen(b,os_(s))))*2
 return t if s==1 else -t
def od(ms,b,t,pl):
 def k(m):
  v=0
  if m==t:v+=9999
  f0,r0=fr(m[0]);f1,r1=fr(m[1])
  if abs(f1-f0)==2:
   v+=500+10*len(m)
   for a,c in zip(m,m[1:]):
    fa,ra=fr(a);fc,rc=fr(c);q=b[ix((fa+fc)//2,(ra+rc)//2)]
    v+=100 if q&1 else 130
  else:
   q=b[m[0]]
   if q&1 and r1==(7 if q<3 else 0):v+=400
   if m in K.get(pl,[]):v+=200
  return -v
 ms.sort(key=k)
def sr(b,s,d,a,be,pl):
 global N
 N+=1
 if N>BUD:raise O
 if d<=0:return qs(b,s,a,be,pl)
 ms=gen(b,s)
 if not ms:return -9999+pl
 y=(tuple(b),s,d);e=TT.get(y);t=e[1] if e else None
 if e:
  if e[2]==0:return e[0]
  if e[2]==1 and e[0]>=be:return e[0]
  if e[2]==2 and e[0]<=a:return e[0]
 od(ms,b,t,pl)
 bs=-10**9;bm=None;al=a
 for m in ms:
  v=-sr(ap(b,m),os_(s),d-1,-be,-al,pl+1)
  if v>bs:bs=v;bm=m
  if v>al:al=v
  if al>=be:
   q=K.setdefault(pl,[])
   if m not in q:q.insert(0,m);del q[2:]
   break
 TT[y]=(bs,bm,2 if bs<=a else 1 if bs>=be else 0)
 return bs
def qs(b,s,a,be,pl):
 global N
 N+=1
 if N>BUD:raise O
 ms=gen(b,s)
 if not ms:return -9999+pl
 f0,r0=fr(ms[0][0]);f1,r1=fr(ms[0][1])
 if abs(f1-f0)!=2:return ev(b,s)
 od(ms,b,None,pl)
 bs=-10**9;al=a
 for m in ms:
  v=-qs(ap(b,m),os_(s),-be,-al,pl+1)
  if v>bs:bs=v
  if v>al:al=v
  if al>=be:break
 return bs
def rt(b,s,d):
 ms=gen(b,s);od(ms,b,None,0);be=-10**9;bm=ms[0];a=-10**9
 for m in ms:
  v=-sr(ap(b,m),os_(s),d-1,-10**9,-a,1)
  if v>be:be=v;bm=m
  if v>a:a=v
 return bm
def best(b,s):
 global N
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 N=0;TT.clear();K.clear();bm=ms[0]
 for d in range(1,13):
  try:bm=rt(b,s,d)
  except O:break
  if N>=BUD:break
 return bm
def ps(p,d):
 r=u.Request(os.environ['MAKEFUN_ENV_URL']+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.load(u.urlopen(r))
def sq(i):
 f,r=fr(i);return chr(97+f)+str(r+1)
def parse(t):
 z=t.split();m={'.':0,'b':1,'B':2,'w':3,'W':4}
 return [m[c] for c in z[0]],1 if z[1]=='b' else 3
if __name__=='__main__':
 while 1:
  g=ps('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   b,s=parse(g['position'])
   m=best(b,s);v=''.join(sq(i) for i in m)
   lm=g.get('legal_moves') or []
   if lm and v not in lm:v=lm[0]
   try:g=ps('/move',{'game':g['game'],'move':v})
   except Exception:
    ok=0
    for a in lm:
     if a!=v:
      try:g=ps('/move',{'game':g['game'],'move':a});ok=1;break
      except Exception:pass
    if not ok:
     try:ps('/resign',{'game':g['game']})
     except Exception:pass
     break
