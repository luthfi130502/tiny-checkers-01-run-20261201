import os,json,urllib.request as u
D=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);q=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x=(r+b)*4+(f+a)//2 if 0<=f+a<8 and 0<=r+b<8 else-1
  y=(r+2*b)*4+(f+2*a)//2 if 0<=f+2*a<8 and 0<=r+2*b<8 else-1
  q.append((x,y))
 D.append(q)
T={};K=[0]*12;H={};N=[0];L=[9000]
class X(Exception):pass
def J(b,s,i,p,r):
 for a,l in D[i]:
  if a>=0 and b[a]*s<0 and l>=0 and b[l]==0:
   v=b[a];w=b[i];b[a]=0;b[i]=0
   k=2*s if w==s and((s>0 and l>27)or(s<0 and l<4))else w
   b[l]=k
   if k!=w:r.append(p+[l])
   else:
    n=len(r);J(b,s,l,p+[l],r)
    if len(r)==n:r.append(p+[l])
   b[l]=0;b[i]=w;b[a]=v
def G(b,s):
 r=[]
 for i,v in enumerate(b):
  if v*s>0:J(b,s,i,[i],r)
 if r:return r
 for i,v in enumerate(b):
  if v*s>0:
   for a,l in D[i]:
    if a>=0 and b[a]==0 and(abs(v)==2 or a//4-i//4==s):r.append([i,a])
 return r
def E(b,s):
 m=n=p=0
 for i,v in enumerate(b):
  if v:
   n+=1;r=i//4;f=(i%4)*2+(r&1)
   if v>0:
    m+=100 if v==1 else 165
    if v==1:p+=7*r+(3 if 2<=f<=5 else 0)+(2 if r==0 else 0)
    else:p+=2 if 2<=f<=5 and 2<=r<=5 else 0
   else:
    m-=100 if v==-1 else 165
    if v==-1:p-=7*(7-r)+(3 if 2<=f<=5 else 0)+(2 if r==7 else 0)
    else:p-=2 if 2<=f<=5 and 2<=r<=5 else 0
 return(m+m*(24-n)//48+p)*s
def A(b,s,g):
 v=b[g[0]];b[g[0]]=0;t=[]
 for k in range(1,len(g)):
  a=g[k-1];c=g[k]
  if abs(c//4-a//4)==2:
   fa=(a%4)*2+(a//4&1);fc=(c%4)*2+(c//4&1)
   j=(a//4+c//4)//2*4+(fa+fc)//2//2;t.append((j,b[j]));b[j]=0
 b[g[-1]]=2*s if v==s and((s>0 and g[-1]>27)or(s<0 and g[-1]<4))else v
 return v,t
def U(b,g,v,t):
 b[g[0]]=v;b[g[-1]]=0
 for j,o in t:b[j]=o
def C(g):return abs(g[1]//4-g[0]//4)==2
def O(g,d):
 g.sort(key=lambda m:(9999+len(m) if C(m) else 5000 if K[d]==m[0]*32+m[1] else H.get((m[0],m[1]),0)),reverse=True)
 return g
def S(b,s,d,a,be,pl,q):
 if q>=40:return 0
 N[0]+=1
 if N[0]>L[0]:raise X
 k=(bytes([v+2 for v in b]),s,d,q)
 e=T.get(k)
 if e:
  v,f=e
  if f==0 or(f==1 and v>=be)or(f==2 and v<=a):return v
 g=G(b,s)
 if not g:return-99999+pl
 if d<=0 and not C(g[0]):return E(b,s)
 o=a;bv=-10**9
 for m in O(g,d if d>0 else 0):
  v,t=A(b,s,m)
  try:sc=-S(b,-s,d-1,-be,-a,pl+1,0 if C(m) else q+1)
  finally:U(b,m,v,t)
  if sc>bv:bv=sc
  if sc>a:a=sc
  if a>=be:
   if d>0 and not C(m):K[d]=m[0]*32+m[1];H[(m[0],m[1])]=H.get((m[0],m[1]),0)+d*d
   if abs(bv)<90000:T[k]=(bv,1)
   return bv
 if abs(bv)<90000:T[k]=(bv,0 if bv>o else 2)
 return bv
def B(b,s,lm,pl,q):
 if len(lm)==1:return lm[0]
 L[0]=22000 if pl<100 else 14000 if pl<180 else 9000
 T.clear();N[0]=0
 bm=lm[0]
 for d in range(2,11):
  cb=-10**9;cm=None
  try:
   for m in O(list(lm),10):
    v,t=A(b,s,m)
    try:sc=-S(b,-s,d-1,-10**9,10**9,1,0 if C(m) else q+1)
    finally:U(b,m,v,t)
    if sc>cb:cb=sc;cm=m
  except X:break
  bm=cm
  if cb>90000:break
 return bm
U0=os.environ.get('MAKEFUN_ENV_URL','')
def P(p,o):
 for _ in range(2):
  try:
   r=u.urlopen(u.Request(U0+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'},method='POST'),timeout=10)
   return json.loads(r.read())
  except Exception:pass
 return{}
def nm(i):return chr(97+(i%4)*2+(i//4&1))+str(i//4+1)
def ix(n):return(int(n[1])-1)*4+(ord(n[0])-97)//2
def main():
 while 1:
  g=P('/game',{})
  if g.get('status')=='done'or'status'not in g:return
  while g.get('status')=='your_move':
   p=g['position'].split();b=[{'b':1,'B':2,'w':-1,'W':-2,'.':0}[c]for c in p[0]];sd=1 if p[1]=='b' else-1
   lm=[[ix(s[i:i+2])for i in range(0,len(s),2)]for s in g['legal_moves']]
   m=B(b,sd,lm,g['plies'],int(p[2]))
   ms=''.join(nm(i)for i in m)
   if ms not in g['legal_moves']:ms=g['legal_moves'][0]
   g=P('/move',{'game':g['game'],'move':ms})
if __name__=='__main__':main()
