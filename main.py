import json,os,sys,urllib.request,urllib.error
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL unset")
def post(p,b):
 q=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q)as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit("env http "+str(e.code))
R=[i//4 for i in range(32)]
F=[(i%4)*2+(i//4&1)for i in range(32)]
NM=["abcdefgh"[F[i]]+str(R[i]+1)for i in range(32)]
S1=[[]for _ in range(32)];S2=[[]for _ in range(32)];J1=[[]for _ in range(32)];J2=[[]for _ in range(32)]
for i in range(32):
 for df in(1,-1):
  for dr in(1,-1):
   f1,r1=F[i]+df,R[i]+dr
   if 0<=f1<8 and 0<=r1<8:
    j=r1*4+(f1-(r1&1))//2
    (S1 if dr>0 else S2)[i].append(j)
    f2,r2=F[i]+2*df,R[i]+2*dr
    if 0<=f2<8 and 0<=r2<8:(J1 if dr>0 else J2)[i].append((j,r2*4+(f2-(r2&1))//2))
SK=[S1[i]+S2[i]for i in range(32)]
JK=[J1[i]+J2[i]for i in range(32)]
PM=[6,10,10,6,3,5,5,3,5,8,8,5,7,11,11,7,9,13,13,9,12,16,16,12,18,22,22,18,0,0,0,0]
def ev(b):
 s=0;m=0;n=0
 for i,p in enumerate(b):
  if p==".":continue
  n+=1
  if p=="b":s+=100+PM[i];m+=100
  elif p=="w":s-=100+PM[31-i];m-=100
  elif p=="B":s+=300+(min(F[i],7-F[i])+min(R[i],7-R[i]))*2;m+=300
  else:s-=300+(min(F[i],7-F[i])+min(R[i],7-R[i]))*2;m-=300
 if n<20:s+=m*(20-n)//48
 return s
def dfs(b,i,jl,side,path,caps,out):
 p=b[i];fd=0
 for m,l in jl[i]:
  q=b[m]
  if q=="."or q.lower()==side or b[l]!=".":continue
  fd=1;b[m]=".";b[i]=".";b[l]=p
  if p.islower()and R[l]in(0,7):out.append((path+(l,),caps+(m,)))
  else:dfs(b,l,jl,side,path+(l,),caps+(m,),out)
  b[m]=q;b[i]=p;b[l]="."
 if not fd and caps:out.append((path,caps))
def gen(b,side):
 out=[]
 for i in range(32):
  p=b[i]
  if p=="."or p.lower()!=side:continue
  dfs(b,i,J1 if p=="b"else J2 if p=="w"else JK,side,(i,),(),out)
 if out:return out
 for i in range(32):
  p=b[i]
  if p=="."or p.lower()!=side:continue
  for j in(S1 if p=="b"else S2 if p=="w"else SK)[i]:
   if b[j]==".":out.append(((i,j),()))
 return out
def do(b,mv):
 path,caps=mv;b=b[:];p=b[path[0]];b[path[0]]="."
 for c in caps:b[c]="."
 if p.islower()and R[path[-1]]in(0,7):p=p.upper()
 b[path[-1]]=p;return b
TT={}
ND=[0]
CAP=12000
class A(Exception):pass
def S(b,side,d,a,be,ncp):
 ND[0]+=1
 if ND[0]>CAP:raise A
 if ncp>=40:return 0
 a0=a
 k="".join(b)+side
 t=TT.get(k);tm=None
 if t:
  tm=t[3]
  if t[0]>=d:
   if t[2]==0:return t[1]
   if t[2]==1:a=max(a,t[1])
   else:be=min(be,t[1])
   if a>=be:return t[1]
 mv=gen(b,side)
 if not mv:return-99999-d
 if d<=0 and not mv[0][1]:
  v=ev(b);return v if side=="b"else-v
 def sc(m):
  s=999999 if m==tm else 0
  if m[1]:s+=10000+sum(300 if b[c].isupper()else 100 for c in m[1])
  elif b[m[0][0]].islower()and R[m[0][-1]]in(0,7):s+=400
  return s
 mv.sort(key=sc,reverse=True)
 o="w"if side=="b"else"b"
 best=-10**9;bm=mv[0];fl=2
 for m in mv:
  v=-S(do(b,m),o,d-1,-be,-a,0 if m[1]else ncp+1)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:fl=1;break
 else:fl=0 if best>a0 else 2
 TT[k]=(d,best,fl,bm)
 return best
def choose(pos,legal):
 f=pos.split();b=list(f[0]);side=f[1];ncp=int(f[2]);ls=set(legal)
 mv=[m for m in gen(b,side)if "".join(NM[s]for s in m[0])in ls]
 if not mv:return legal[0]
 if len(mv)==1:return "".join(NM[s]for s in mv[0][0])
 o="w"if side=="b"else"b";best=mv[0];ND[0]=0
 for d in range(2,15):
  cur=None;v=-10**9;a=-10**9
  try:
   for m in mv:
    s=-S(do(b,m),o,d-1,-10**9,-a,0 if m[1]else ncp+1)
    if s>v:v=s;cur=m
    if s>a:a=s
  except A:break
  if cur:best=cur;mv.remove(cur);mv.insert(0,cur)
 return "".join(NM[s]for s in best[0])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 TT.clear()
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
print("done",file=sys.stderr)
