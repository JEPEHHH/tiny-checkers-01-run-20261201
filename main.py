import json,os,sys,urllib.error as E,urllib.request as R
U=None
F="abcdefgh"
SQ=[(i>>2,(i&3)*2+((i>>2)&1))for i in range(32)]
D4=[(-1,-1),(-1,1),(1,-1),(1,1)]
B=[[-1]*4 for i in range(32)]
for i in range(32):
 r,f=SQ[i]
 for d,(dr,df) in enumerate(D4):
  nr,nf=r+dr,f+df
  if 0<=nr<8 and 0<=nf<8:B[i][d]=nr*4+nf//2
V={'.':0,'b':1,'B':2,'w':3,'W':4}
T={};N=[0];C=[100000]
KM=[[0,0]for _ in range(30)];HR=[0]*1024
CL=15000
def g(b,s):
 cp=[];st=[];fw=(2,3)if s==1 else(0,1)
 for i in range(32):
  c=b[i]
  if not c or(c+1>>1)!=s:continue
  for d in((0,1,2,3)if c%2==0 else fw):
   j=B[i][d]
   if j<0:continue
   if not b[j]:st.append((i,j))
   elif(b[j]+1>>1)!=s:
    l=B[j][d]
    if l>=0 and not b[l]:cp.append((i,j,l))
 if not cp:return[(t,0)for t in st]
 o=[]
 for c in cp:x(b,s,b[c[0]],c[2],[c[0],c[1],c[2]],{c[1]},o)
 return o if o else[(c[0],c[2]),1]
def x(b,s,c,i,p,jn,o):
 k=c%2==0
 for d in((0,1,2,3)if k else((2,3)if s==1 else(0,1))):
  j=B[i][d]
  if j<0 or j in jn:continue
  e=b[j]
  if not e or(e+1>>1)==s:continue
  l=B[j][d]
  if l<0 or b[l]:continue
  m=1;np=p+[j,l];nj=jn|{j}
  if k or not((s==1 and SQ[l][0]==7)or(s==2 and not SQ[l][0])):x(b,s,c,l,np,nj,o)
  else:o.append((np,len(nj)))
 if not m and jn:o.append((p,len(jn)))
def a(b,m):
 n=b[:];n[m[0]]=0
 for j in m[1:-1:2]:n[j]=0
 c=b[m[0]];l=m[-1]
 if c<3 and((c==1 and SQ[l][0]==7)or(c==3 and not SQ[l][0])):c+=1
 n[l]=c
 return n
def e(b,s):
 v=0;t=0
 for i in range(32):
  c=b[i]
  if not c:continue
  r,f=SQ[i];p=1 if(c+1>>1)==s else-1
  if c%2==0:
   t+=1;w=100
   w+=(6-abs(3.5-r))*4+(6-abs(3.5-f))*4
   if r in(0,7):w+=8
  else:
   w=130
   w+=(3*r if c==1 else 3*(7-r))
   if f in(0,7):w+=5
   if(c==1 and not r)or(c==3 and r==7):w+=20
  v+=w*p
 if t<6:v*=1+(6-t)/6
 return v
def sk(b,s,d,al,be,km):
 N[0]+=1
 if N[0]>C[0]:return al
 k=bytes(b),s;u=T.get(k);bm=None
 if u:
  bm=u[3]
  if u[0]>=d:
   if u[2]==0:return u[1]
   if u[2]==1:
    if u[1]>al:al=u[1]
   elif u[1]<be:be=u[1]
   if al>=be:return u[1]
 mv=g(b,s)
 if not mv:return-90000+d
 if d<1:return qs(b,s,al,be)
 def mo(m):
  p=m[0]
  h=HR[p[0]*32+p[1]]if len(p)==2 else HR[p[0]*32+p[2]]
  kb=KM[d][0]==p[0]or KM[d][1]==p[0]
  cb=0
  if len(p)>=2:
   pc=b[p[0]]
   if pc>0:
    re=p[-1]>>2
    if(pc==1 and re==7)or(pc==3 and re==0):cb=2
  return(-m[1],cb,kb,h,p[0]!=km,p[0])
 bv=-99999;fl=2
 for m in sorted(mv,key=mo):
  c=-sk(a(b,m[0]),3-s,d-1,-be,-al,d-1)
  if len(m[0])==2:HR[m[0][0]*32+m[0][1]]+=1
  else:HR[m[0][0]*32+m[0][2]]+=2
  if c>bv:bv=c;fl=0;bm=m[0]
  if bv>al:al=bv
  if al>=be:
   if len(bm)==2:HR[bm[0]*32+bm[1]]+=3
   else:HR[bm[0]*32+bm[2]]+=3
   break
 if d<30:KM[d][0]=bm[0];KM[d][1]=km
 if N[0]<=C[0]:T[k]=(d,bv,fl,bm)
 return bv
def qs(b,s,al,be):
 mv=g(b,s)
 if not mv or not mv[0][1]:return e(b,s)
 bv=-99999
 for m in mv:
  c=-qs(a(b,m[0]),3-s,-be,-al)
  if c>bv:bv=c
  if bv>al:al=bv
  if al>=be:break
 return bv
def ms(p):return"".join(F[SQ[i][1]]+str(SQ[i][0]+1)for i in(p if len(p)<3 else p[::2]))
def P(p,b=None):
 global U
 if not U:U=os.environ.get("MAKEFUN_ENV_URL")
 if not U:sys.exit("MAKEFUN_ENV_URL not set")
 q=R.Request(U+p,data=json.dumps(b or{}).encode(),headers={"content-type":"application/json"})
 with R.urlopen(q,timeout=8)as r:return json.load(r)
def choose(pos,lm):
 global CL
 b=[V[c]for c in pos.split()[0]];s=1 if pos.split()[1]=="b"else 2
 T.clear();N[0]=0;bt=lm[0];t0=time.time()
 lim=min(350,CL//20)/1000.0
 for dp in range(2,40):
  sk(b,s,dp,-99999,99999,-1)
  if N[0]>C[0]or time.time()-t0>lim:break
  u=T.get((bytes(b),s))
  if u and u[3]and ms(u[3])in lm:bt=ms(u[3])
 return bt
if __name__=="__main__":
 while True:
  z=P("/game")
  if z.get("status")=="done":break
  if z.get("status")!="your_move":
   z=P("/game");continue
  try:
   lm=z["legal_moves"]
   if len(lm)==1:z=P("/move",{"game":z["game"],"move":lm[0]});continue
   CL=z.get("clock_left_ms",15000)
   z=P("/move",{"game":z["game"],"move":choose(z["position"],lm)})
  except Exception:
   if z.get("status")=="your_move"and z.get("legal_moves"):z=P("/move",{"game":z["game"],"move":z["legal_moves"][0]})
   else:break
