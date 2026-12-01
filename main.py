import os,json,urllib.request as U;E=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):return json.load(U.urlopen(U.Request(E+p,data=json.dumps(b).encode())))
S=[];J=[];IX={};MP=[];KP=[];MD=[-1]*1024;AV=(0,0,2,4,7,11,16,0)
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);IX["abcdefgh"[f]+str(r+1)]=s
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df;sv=a*4+b//2 if 0<=a<8 and 0<=b<8 else-1;S.append(sv);a,b=r+2*dr,f+2*df;jv=a*4+b//2 if 0<=a<8 and 0<=b<8 else-1;J.append(jv)
  if jv>=0:MD[s*32+jv]=sv
 m=AV[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(r==0)*((f in(2,6))*8+(f==4)*4);MP.append(m);KP.append(3*(min(f,7-f)+min(r,7-r))-6)
B=W=K=Y=Q=ND=LIM=0;TT={};KL=[0]*260;HS=[0]*2048;ST=[];AB=ValueError;L=lambda b:b.bit_length()-1
def gen():
 us,th=(W,B)if Y else(B,W);oc=us|th;cr=15<<(28*(not Y));mf=Y*2;out=[]
 def jm(st,sq,kg,o,t,tk):
  an=0
  for d in(range(4)if kg else range(mf,mf+2)):
   ld=J[sq*4+d]
   if ld<0 or o>>ld&1:continue
   md=S[sq*4+d]
   if not t>>md&1:continue
   an=1;tt=tk|1<<md
   if not kg and cr>>ld&1:out.append(st|ld<<5|1024|tt<<11)
   else:jm(st,ld,kg,o&~(1<<md),t&~(1<<md),tt)
  if not an and tk:out.append(st|sq<<5|tk<<11)
 m=us
 while m:b=m&-m;q=L(b);m^=b;jm(q,q,K>>q&1,oc&~b,th,0)
 if out:return out
 m=us
 while m:
  b=m&-m;q=L(b);m^=b;kg=K>>q&1
  for d in(range(4)if kg else range(mf,mf+2)):
   to=S[q*4+d]
   if to>=0 and not oc>>to&1:out.append(q|to<<5|((not kg and cr>>to&1)<<10))
 return out
def ev():
 s=0
 for mm,sg in((B,1),(W,-1)):
  m=mm
  while m:
   b=m&-m;q=L(b);m^=b;qq=q if sg>0 else 31-q;s+=sg*(130+KP[qq]if K>>q&1 else 100+MP[qq])
 s+=s*(24-(B|W).bit_count())//96;return s*(1-2*Y)
def mk(mv):
 global B,W,K,Y,Q;ST.append((B,W,K,Y,Q));fr=mv&31;to=mv>>5&31;cp=mv>>11;us=Y;wk=K>>fr&1;nk=wk or mv&1024
 if not us:B=B&~(1<<fr)|1<<to;W&=~cp
 else:W=W&~(1<<fr)|1<<to;B&=~cp
 K&=~cp
 if wk:K=K&~(1<<fr)|1<<to
 elif nk:K|=1<<to
 Q=0 if cp else Q+1;Y=1-us
def um():
 global B,W,K,Y,Q;B,W,K,Y,Q=ST.pop()
def sc(mv,ply,tm):
 if mv==tm:return 6000000
 cp=mv>>11
 if cp:return 5000000+cp.bit_count()*40+(cp&K).bit_count()*30+(mv>>10&1)
 if mv&1024:return 4000000
 if mv==KL[ply*2]:return 3000001
 if mv==KL[ply*2+1]:return 3000000
 return HS[Y*1024+(mv&1023)]
def sr(d,a,b,ply):
 global ND;ND+=1
 if ND>LIM:raise AB
 if Q>=40:return 0
 ms=gen()
 if not ms:return-100000+ply
 if d<=0 and not ms[0]>>11:return ev()
 k=B|W<<32|K<<64|Y<<96|Q<<97;tm=0;e=TT.get(k)
 if e:
  tm=e[3]
  if e[0]>=d:
   s=e[2]
   if e[1]==0:return s
   if e[1]==1 and s>=b:return s
   if e[1]==2 and s<=a:return s
 ms.sort(key=lambda m:-sc(m,ply,tm));a0=a;bst=-200000;bm=ms[0]
 for i,mv in enumerate(ms):
  mk(mv)
  if i>2 and d>2 and not mv>>11 and not mv&1024:
   v=-sr(d-2,-a-1,-a,ply+1)
   if v>a:v=-sr(d-1,-b,-a,ply+1)
  else:v=-sr(d-1,-b,-a,ply+1)
  um()
  if v>bst:bst=v;bm=mv
  if v>a:a=v
  if a>=b:
   if not mv>>11 and not mv&1024:
    if KL[ply*2]!=mv:KL[ply*2+1]=KL[ply*2];KL[ply*2]=mv
    HS[Y*1024+(mv&1023)]+=d*d
   break
 TT[k]=(d,2*(bst<=a0)+(bst>=b),bst,bm);return bst
def choose(pos,legal,plies):
 global B,W,K,Y,Q,ND,LIM,TT,KL,HS
 if len(legal)==1:return legal[0]
 p=pos.split();B=W=K=0;ST.clear()
 for i,c in enumerate(p[0]):
  if c in"bB":B|=1<<i
  if c in"wW":W|=1<<i
  if c in"BW":K|=1<<i
 Y=p[1]=="w";Q=int(p[2]);TT={};KL=[0]*260;HS=[0]*2048;ms=gen();pc=B.bit_count()+W.bit_count();LIM=(10000,15000,24000)[(pc<11)+(pc<7)];bm=ms[0];ND=0
 try:
  for d in range(1,40):
   a=-200000;bs=-200000;cb=bm;ms.sort(key=lambda m:-sc(m,0,bm))
   for mv in ms:
    mk(mv);v=-sr(d-1,-200000,200000,1);um()
    if v>bs:bs=v;cb=mv
    if v>a:a=v
   bm=cb
   if ND>LIM*.65:break
 except AB:pass
 fr=bm&31;to=bm>>5&31;cp=bm>>11
 for lg in legal:
  path=[IX[lg[i:i+2]]for i in range(0,len(lg),2)]
  if path[0]!=fr or path[-1]!=to:continue
  c=0
  for u,v in zip(path,path[1:]):
   w=MD[u*32+v]
   if w>=0:c|=1<<w
  if c==cp:return lg
 return legal[0]
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"],g["plies"])})
