import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
NB=12000;MT=10**5
R=[1,1,-1,-1];C=[-1,1,-1,1]
S=[-1]*128;J=[-1]*128
MP=[0]*32;KP=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);a=[0,0,3,6,10,16,24,0][r]
 a+=3*(2<=r<=5 and 2<=f<=5);a-=f in(0,7)
 if r==0:a+=8 if f in(2,6) else 4 if f==4 else 0
 MP[q]=a;KP[q]=3*(min(f,7-f)+min(r,7-r))-6
 for d in range(4):
  x=r+R[d];y=f+C[d]
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
  x+=R[d];y+=C[d]
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+(y>>1)
CR=[15<<28,15]
DR=[range(2),range(2,4),range(4),range(4)]
SK=lambda t:-t[0]
TT={};KL=[0]*400;HI=[0]*2048;ND=[0];LM=[NB];AB=[0]
def ev(B,W,K,sd):
 m=0;p=0;b=B|W
 while b:
  x=b&-b;s=x.bit_length()-1;b^=x;k=K>>s&1
  if B&x:m+=150 if k else 100;p+=KP[s] if k else MP[s]
  else:m-=150 if k else 100;p-=KP[31-s] if k else MP[31-s]
 v=m+p+m*(24-(B|W).bit_count())//96
 return v if not sd else -v
def gn(B,W,K,sd):
 us=[B,W][sd];th=[W,B][sd];oc=B|W;mv=[];st=[]
 def jp(sq,fr,kg,oc,th,tk,ph):
  a=0
  for d in DR[kg*2+sd]:
   l=J[sq*4+d]
   if l<0 or oc>>l&1:continue
   md=S[sq*4+d]
   if not th>>md&1:continue
   a=1;n=tk|1<<md
   if not kg and CR[sd]>>l&1:mv.append((fr,l,n,1,ph+(l,)))
   else:jp(l,fr,kg,oc&~(1<<md),th&~(1<<md),n,ph+(l,))
  if not a and tk:mv.append((fr,sq,tk,0,ph))
 z=us
 while z:
  x=z&-z;s=x.bit_length()-1;z^=x;kg=K>>s&1;jp(s,s,kg,oc&~x,th,0,(s,))
  for d in DR[kg*2+sd]:
   t=S[s*4+d]
   if t>=0 and not oc>>t&1:st.append((s,t,0,1 if not kg and CR[sd]>>t&1 else 0,(s,t)))
 return mv if mv else st
def mk(B,W,K,sd,m):
 fr,to,tk,cr,_=m;kg=K>>fr&1|cr;nK=(K&~(1<<fr)&~tk)|(1<<to if kg else 0)
 if sd==0:return B&~(1<<fr)|1<<to,W&~tk,nK
 return B&~tk,W&~(1<<fr)|1<<to,nK
def sr(B,W,K,sd,q,dep,al,be,p,gp):
 ND[0]+=1
 if ND[0]>LM[0]:AB[0]=1;return 0
 if q>=40 or gp+p>=400:return 0
 mv=gn(B,W,K,sd)
 if not mv:return -MT+p
 if p>=128 or dep<=0 and not mv[0][2]:return ev(B,W,K,sd)
 tm=-1;tu=gp<380;k=(B,W,K,sd,q)
 if tu:
  e=TT.get(k)
  if e and e[0]>=dep:
   s=e[1]
   if s>9e4:s-=p
   elif s<-9e4:s+=p
   if e[3]==0 or e[3]==1 and s>=be or e[3]==2 and s<=al:return s
   tm=e[2]
 sc=[]
 for m in mv:
  v=0;id=m[0]*32+m[1];t=m[2]
  if id==tm:v=10**7
  elif t:
   v=1000+(t&K).bit_count()*275+(t&~K).bit_count()*100
   if m[3]:v+=200
  elif id==KL[p*2]:v=500
  elif id==KL[p*2+1]:v=400
  else:v=HI[sd*1024+id]
  sc.append((v,m))
 sc.sort(key=SK)
 a0=al;best=-MT-1;bm=mv[0]
 for _,m in sc:
  nB,nW,nK=mk(B,W,K,sd,m);s=-sr(nB,nW,nK,sd^1,0 if m[2] else q+1,max(0,dep-1),-be,-al,p+1,gp+1)
  if AB[0]:return 0
  if s>best:best=s;bm=m
  al=max(al,s)
  if al>=be:
   if not m[2] and not m[3]:
    id=m[0]*32+m[1]
    if KL[p*2]!=id:KL[p*2+1]=KL[p*2];KL[p*2]=id
    HI[sd*1024+id]+=dep*dep+1
   break
 if tu:
  if len(TT)>250000:TT.clear()
  st=best+p if best>9e4 else best-p if best<-9e4 else best
  TT[k]=(dep,st,bm[0]*32+bm[1],2 if best<=a0 else 1 if best>=be else 0)
 return best
def best(B,W,K,sd,q,gp):
 mv=gn(B,W,K,sd)
 if len(mv)==1:return mv[0]
 od=[(0,m) for m in mv];bm=mv[0];ND[0]=0;AB[0]=0
 for d in range(1,65):
  LM[0]=10**9 if d==1 else NB;al=-MT-1
  for i,(o,m) in enumerate(od):
   nB,nW,nK=mk(B,W,K,sd,m);s=-sr(nB,nW,nK,sd^1,0 if m[2] else q+1,d-1,-MT-1,-al,1,gp+1)
   if AB[0]:break
   od[i]=(s,m)
   if s>al:al=s
  if AB[0]:break
  od.sort(key=SK);bm=od[0][1]
  if od[0][0]>99800:break
 return bm
def post(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(r) as x:return json.load(x)
def tx(m):return "".join(chr(97+(s&3)*2+(s>>2&1))+str(s//4+1) for s in m[4])
def parse(t):
 s,sd,q=t.split();B=W=K=0
 for i,ch in enumerate(s):
  if ch!='.':
   if ch in 'bB':B|=1<<i
   else:W|=1<<i
   if ch.isupper():K|=1<<i
 return B,W,K,0 if sd=='b' else 1,int(q)
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,W,K,sd,q=parse(g["position"])
  g=post("/move",{"game":g["game"],"move":tx(best(B,W,K,sd,q,g["plies"]))})
