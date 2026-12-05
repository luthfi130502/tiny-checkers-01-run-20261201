import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("e")
def P(p,b):
 try:
  q=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
  with u.urlopen(q)as r:return json.load(r)
 except Exception as e:return{"error":str(e)}
NB=[]
for i in range(32):
 r,c=i>>2,(i&3)*2+(i>>2&1);t=[]
 for dr,dc in((-1,-1),(-1,1),(1,-1),(1,1)):
  a,b=r+dr,c+dc
  t.append(a*4+(b-(a&1))//2 if 0<=a<8 and 0<=b<8 and(b-(a&1))%2==0 else-1)
 NB.append(tuple(t))
Z=[];z=987654321
for i in range(32):
 w=[]
 for _ in range(5):
  z=(z*6364136223846793005+1442695040888963407)&(1<<64)-1;w.append(z)
 Z.append(tuple(w))
MB=[];MW=[];KB=[];KW=[]
for i in range(32):
 r,c=i>>2,(i&3)*2+(i>>2&1);n=4 if 2<=c<=5 else 0
 MB.append(100+6*r+n+(8 if r==0 else 0))
 MW.append(-100-6*(7-r)-n-(8 if r==7 else 0))
 k=300+2*max(0,6-abs(2*r-7)-abs(2*c-7))
 KB.append(k);KW.append(-k)
T=(KW,MW,0,MB,KB)
def ev(B):
 e=0
 for i,p in enumerate(B):
  if p:
   e+=T[p+2][i]
   if abs(p)==1:
    f=(2,3)if p>0 else(0,1)
    a=NB[i][f[0]];b=NB[i][f[1]]
    if(a<0 or B[a])and(b<0 or B[b]):e+=12 if p<0 else-12
 return e
def gn(B,s):
 C=[];Q=[]
 def J(i,p,c,f,d):
  m=0
  for x in d:
   a=NB[i][x]
   if a<0:continue
   q=B[a]
   if q*s>=0:continue
   l=NB[a][x]
   if l<0 or B[l]:continue
   B[i]=0;B[a]=0;B[l]=p
   if abs(p)==1 and(l>>2)==(0 if s<0 else 7):C.append((f,l,c+(a,)))
   else:J(l,p,c+(a,),f,d)
   B[i]=p;B[a]=q;B[l]=0;m=1
  if not m and c:C.append((f,i,c))
 for i,p in enumerate(B):
  if p*s<=0:continue
  d=(0,1,2,3)if abs(p)==2 else((2,3)if s>0 else(0,1))
  for x in d:
   a=NB[i][x]
   if a>=0 and not B[a]:Q.append((i,a,()))
  J(i,p,(),i,d)
 return C or Q
def ap(B,h,m):
 f,t,c=m;p=B[f];C=list(B);C[f]=0;hh=h^Z[f][p+2]
 for a in c:hh^=Z[a][C[a]+2];C[a]=0
 n=p
 if abs(p)==1 and(t>>2)==(0 if p<0 else 7):n=p*2
 C[t]=n;hh^=Z[t][n+2]
 return C,hh
class X(Exception):pass
TT={};NN=0;NC=20000
def sr(B,s,d,a,b,h,pl):
 global NN;NN+=1
 if NN>NC:raise X
 k=(h,s);t=TT.get(k)
 if t and t[0]>=d:
  if t[1]==0:return t[2]
  if t[1]==1:a=max(a,t[2])
  else:b=min(b,t[2])
  if a>=b:return t[2]
 M=gn(B,s)
 if not M:return-99999+pl
 if d<=0 and not M[0][2]:
  e=ev(B);return e if s>0 else-e
 if t and t[3] in M:
  M.remove(t[3]);M.insert(0,t[3])
 else:M.sort(key=lambda m:len(m[2]),reverse=True)
 a0=a;bv=-10**6;bm=M[0]
 for m in M:
  C,hh=ap(B,h,m)
  v=-sr(C,-s,d-1,-b,-a,hh,pl+1)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=b:break
 if abs(bv)<90000:
  f=0
  if bv<=a0:f=2
  elif bv>=b:f=1
  TT[k]=(d,f,bv,bm)
 return bv
def si(nm):
 f=ord(nm[0])-97;r=int(nm[1])-1
 return r*4+(f-(r&1))//2
def am(B,h,mv):
 q=[si(mv[i:i+2])for i in range(0,len(mv),2)]
 C=list(B);p=C[q[0]];C[q[0]]=0;hh=h^Z[q[0]][p+2]
 for a,b in zip(q,q[1:]):
  if abs((b>>2)-(a>>2))==2:
   ar,ac=a>>2,(a&3)*2+(a>>2&1);br,bc=b>>2,(b&3)*2+(b>>2&1)
   mr,mc=(ar+br)//2,(ac+bc)//2;mi=mr*4+(mc-(mr&1))//2
   hh^=Z[mi][C[mi]+2];C[mi]=0
 n=p
 if abs(p)==1 and(q[-1]>>2)==(0 if p<0 else 7):n=p*2
 C[q[-1]]=n;hh^=Z[q[-1]][n+2]
 return C,hh
def ch(pos,legal):
 global NN
 ps=pos.split();B=[0]*32
 for i,o in enumerate(ps[0]):B[i]={'b':1,'B':2,'w':-1,'W':-2}.get(o,0)
 s=1 if ps[1]=='b' else-1
 h=0
 for i,p in enumerate(B):
  if p:h^=Z[i][p+2]
 if len(legal)==1:return legal[0]
 NN=0;TT.clear();best=legal[0]
 legal=sorted(legal,key=lambda m:(-len(m),m))
 for d in range(1,10):
  try:
   s2=[]
   for mv in legal:
    C,hh=am(B,h,mv)
    s2.append((-sr(C,-s,d-1,-10**6,10**6,hh,1),mv))
   s2.sort(reverse=True)
   best=s2[0][1];legal=[m for _,m in s2]
  except X:break
 return best
while True:
 g=P("/game",{})
 if g.get("status")=="done":break
 if"error"in g:break
 while g.get("status")=="your_move":
  lg=g["legal_moves"]
  mv=ch(g["position"],lg)
  g=P("/move",{"game":g["game"],"move":mv})
  if"error"in g:
   g=P("/move",{"game":g["game"],"move":lg[0]})
