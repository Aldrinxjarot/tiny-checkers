import os,json
from http.client import HTTPConnection as HC
E=os.environ["MAKEFUN_ENV_URL"].split("//")[1].split("/")[0]
if ":"in E:H,P=E.split(":");P=int(P)
else:H,P=E,80
C=HC(H,P,timeout=60)
def Q(p,o):
 global C
 for _ in range(3):
  try:
   C.request("POST",p,json.dumps(o),{"Content-Type":"application/json"});r=C.getresponse();return json.loads(r.read())
  except Exception:C=HC(H,P,timeout=60)
 raise SystemExit
NM=[chr(97+2*(i&3)+((i>>2)&1))+str((i>>2)+1)for i in range(32)]
AV=[0,2,4,7,11,16,22,0]
TT={};KL={};nd=0;BD=60000;KV=175
class X(Exception):pass
def D(p,s,k):return(0,1,2,3)if k&p else((0,1)if s==0 else(2,3))
def st(x,d):
 if d==0:return((x&0xE0E0E0E)<<3|(x&0xF0F0F0F0)<<4)&0xFFFFFFFF
 if d==1:return((x&0xF0F0F0F)<<4|(x&0x70707070)<<5)&0xFFFFFFFF
 if d==2:return(x&0xF0F0F0F0)>>4|(x&0xE0E0E0E)>>5
 return(x&0x70707070)>>3|(x&0xF0F0F0F)>>4
def mv(b,w,k,s,f,t,c):
 if s:w^=f|t
 else:b^=f|t
 if c:
  if s:b^=c
  else:w^=c
  if k&c:k^=c
 if k&f:k^=f|t
 elif(t>>28)or(s and t<16):k|=t
 return b,w,k
def J(b,w,k,p,s,pth,hv,out):
 o=b|w;f=w if s==0 else b;kg=k&p
 for d in D(p,s,k):
  m=st(p,d)
  if m&f:
   l=st(m,d)
   if l and not l&o:
    nb,nw,nk=mv(b,w,k,s,p,l,m);v=hv+(300 if k&m else 100)
    if(nk&l)and not kg:out.append((nb,nw,nk,v,1,pth+[l]))
    else:
     n=len(out);J(nb,nw,nk,l,s,pth+[l],v,out)
     if len(out)==n:out.append((nb,nw,nk,v,1,pth+[l]))
def gen(b,w,k,s,wq,wp):
 own=b if s==0 else w;caps=[];x=own
 while x:
  l=x&-x;x^=l;J(b,w,k,l,s,[l],0,caps)
 if caps or not wq:return caps,[]
 qui=[];o=b|w;x=own
 while x:
  l=x&-x;x^=l
  for d in D(l,s,k):
   t=st(l,d)&~o
   if t:
    nb,nw,nk=mv(b,w,k,s,l,t,0)
    qui.append((nb,nw,nk,50 if nk&l and not k&l else 0,0,[l,t]if wp else 0))
 return caps,qui
def ev(b,w,k):
 bk=b&k;wk=w&k;bm=b&~k;wm=w&~k
 mat=100*(bm.bit_count()-wm.bit_count())+KV*(bk.bit_count()-wk.bit_count())
 s=mat
 for x,g in((bm,1),(wm,-1)):
  while x:
   l=x&-x;x^=l;i=l.bit_length()-1;r=i>>2
   s+=g*(AV[r if g>0 else 7-r]+(3 if r==(0 if g>0 else 7) else 0)+(4 if 12<=i<20 else 0))
 for x,g in((bk,6),(wk,-6)):
  while x:
   l=x&-x;x^=l
   if 12<=l.bit_length()-1<20:s+=g
 return s+mat*(24-b.bit_count()-w.bit_count())//40
def S(b,w,k,s,dp,a,be,ply,nc):
 global nd;nd+=1
 if nd>BD:raise X()
 if nc>=40:return 0
 key=(b,w,k,s);e=TT.get(key);bm=0
 if e:
  bm=e[3]
  if e[0]>=dp:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   else:be=min(be,e[1])
   if a>=be:return e[1]
 caps,qui=gen(b,w,k,s,dp>0,0)
 if caps:ms=caps
 elif dp<=0:return ev(b,w,k)if s==0 else-ev(b,w,k)
 else:ms=qui
 if not ms:return-99999+ply
 ks=KL.get(ply,())
 ms.sort(key=lambda m:m[3]+(9999 if(m[0],m[1],m[2])==bm else 0)+(8000 if(m[0],m[1],m[2])in ks else 0),reverse=True)
 v=-999999;bk=0;a0=a;fst=1
 for nb,nw,nk,h,cf,pt in ms:
  ndp=dp-1 if dp>0 else 0;ncc=0 if cf else nc+1
  if fst:u=-S(nb,nw,nk,s^1,ndp,-be,-a,ply+1,ncc);fst=0
  else:
   u=-S(nb,nw,nk,s^1,ndp,-a-1,-a,ply+1,ncc)
   if a<u<be:u=-S(nb,nw,nk,s^1,ndp,-be,-a,ply+1,ncc)
  if u>v:v=u;bk=(nb,nw,nk)
  if v>a:a=v
  if a>=be:
   if not cf and bk not in ks:KL[ply]=([bk]+list(ks))[:2]
   break
 TT[key]=(dp,v,1 if v>=be else(2 if v<=a0 else 0),bk)
 if len(TT)>500000:TT.clear()
 return v
def pick(b,w,k,s,nc):
 global nd
 caps,qui=gen(b,w,k,s,1,1);ms=caps if caps else qui
 if len(ms)==1:return "".join(NM[x.bit_length()-1]for x in ms[0][5])
 ch=ms[0];nd=0
 for dp in range(1,64):
  ms.sort(key=lambda m:m is not ch)
  try:
   v=-999999;bm=ch
   for m in ms:
    u=-S(m[0],m[1],m[2],s^1,dp-1,-999999,-v,1,0 if m[4] else nc+1)
    if u>v:v=u;bm=m
   ch=bm
  except X:break
  if nd>12000:break
 return "".join(NM[x.bit_length()-1]for x in ch[5])
while 1:
 g=Q("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  ps=g["position"].split();bd=ps[0];s=0 if ps[1]=="b" else 1;nc=int(ps[2]);b=w=k=0
  for i,ch in enumerate(bd):
   if ch!=".":
    if ch in"bB":b|=1<<i
    else:w|=1<<i
    if ch.isupper():k|=1<<i
  try:m=pick(b,w,k,s,nc)
  except Exception:m=""
  if m not in g["legal_moves"]:m=g["legal_moves"][0]
  g=Q("/move",{"game":g["game"],"move":m})
