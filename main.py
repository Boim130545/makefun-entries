import json,os,sys,urllib.request,zlib,base64
F="abcdefgh"
M=json.loads(zlib.decompress(base64.b85decode(b"c${TcORn2647^H^bySFyWZAvQTRgl?dxS2F-n}L{Ln$qgz_vv3I~?lw^FyBBAD^H7^(e>vAMw9G+v_o~D0tqhH6D1ijph#%o&Jb#6R;y1>vsI`4Rr}qdBkCR?Y<rY2aGAUJDwxfdOSw@5Sld<H3(}isw<Tmdp+E#OXvNYAy$`WSy9UJa%A{zCBpL)aS2XBpV_Q_%2b|yO4GKk+(yuS88XE<7LuA~C5^+1DH&g{$ER5Os6fnf_~4n7@WdWw$OLBw7X_CzH!>6IVgLmSEE&9MyG+{*v)2k?w~b0p!pc6b6>wAlr5y>Ig)LVJAjPjR&?_7XP)Sc*lvP%@F%w$KI-sJKHQJy_Ao~cd_>#cs8EQ}^L2=G7DU2z65`cZaeX;7O<F$|*77nW>ZCp^Sh=-oo!sQBT?67T`yXd*cQfJ?(Zxvl_c`mradoK^*CIB=tAf$m%C2iBohLw~I@SxPD{YqRp07v%a%vPRRKctqxixn0&ven-Lj;_~~^{|fBY6zvGMt~VG9H3oY&h!xGi3NL{sZ^3-%3vu<kXQoGm0CdyiDaZ1Wjg`q45y^-x{!u5B(ahFt8A;CFc(|*Wl|HE?;O-Z?M8e@#!`^!|4DjmPIk@!@=r?xZ66e6Y-xcXV;9{h@t?qj6oI2<HFM9Fd^d)}8)l1c%VQ;7^K}(7hmcPkFW~`<$&F>Di-u%h9B5bHHNr7*(Eg;|O6&(87ZMm@st{7y`H;<h0M%OAoelDC^c7TWXqsSVOvgk)g^?@zE;w0$02$eNmF?6*w~*y%-J>~OP+4`h#@PCAMs`?`9-q8ww21V8SMZ!<j8yNWiXmMvT!o+&mN91#u;sI9ycWANvtWHi-$pv2fl3ZoXjXnN@<~8g$~y9(tolIKnLWK$4@*RTqUg+v=5<LAu+fA&9IK>@k<1zpqC6=q8zyf6%ue*P%6{Mq4Fh5K9cU6~CEEpw%uMIxPjex_TM?8K6pqk?v|+BCX|9E>Mh=q<BOsjxR4}vZ@;b&MaE7rM<%oFXdYf>%^}egZ_&J%dn*86s?wUV;`0bdtRZh5Da@y{P+OA=u+bxP04ym`A^Yrs3;VFCm`gy;K&TsY4U*$CPzy")).decode())
W1,b1,W2,b2,sc=M["W1"],M["b1"],M["W2"],M["b2"],M["sc"]
def post(p,b):
 req=urllib.request.Request(os.environ.get("MAKEFUN_ENV_URL")+p,data=json.dumps(b).encode(),headers={"C":"J"})
 with urllib.request.urlopen(req) as res:return json.load(res)
def rf(i):
 r=i//4;return r,(i%4)*2+(r%2)
def fr(r,f):
 return r*4+f//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else None
def sq(i):
 r,f=rf(i);return F[f]+str(r+1)
def idx(s):
 return int(s[1])*4-4+F.index(s[0])//2
def apply(b,m):
 b=list(b);s=[idx(m[i:i+2]) for i in range(0,len(m),2)];p=b[s[0]];b[s[0]]='.'
 for i in range(len(s)-1):
  r1,f1=rf(s[i]);r2,f2=rf(s[i+1])
  if abs(r1-r2)==2:b[fr((r1+r2)//2,(f1+f2)//2)]='.'
 if(p=='b' and s[-1]>27)or(p=='w' and s[-1]<4):p=p.upper()
 b[s[-1]]=p;return"".join(b)
def gen(b,t):
 res=[]
 def jm(i,p,path,cur):
  r,f=rf(i)
  for dr,df in([(1,1),(1,-1),(-1,1),(-1,-1)] if p.isupper() else [(1,1),(1,-1)] if p=='b' else [(-1,1),(-1,-1)]):
   mm,d=fr(r+dr,f+df),fr(r+2*dr,f+2*df)
   if d is not None and cur[d]=='.' and cur[mm]!='.' and cur[mm].lower()!=t:
    nb=list(cur);nb[i]=nb[mm]='.';nb[d]=p
    np=p.upper() if(p=='b' and d>27)or(p=='w' and d<4)else p
    if np!=p:res.append(path+[d])
    else:
     if not jm(d,np,path+[d],"".join(nb)):res.append(path+[d])
  return res
 for i in range(32):
  if b[i].lower()==t:jm(i,b[i],[i],b)
 if res:return["".join(sq(x) for x in p) for p in res]
 for i in range(32):
  p=b[i]
  if p.lower()==t:
   r,f=rf(i)
   for dr,df in([(1,1),(1,-1),(-1,1),(-1,-1)] if p.isupper() else [(1,1),(1,-1)] if p=='b' else [(-1,1),(-1,-1)]):
    d=fr(r+dr,f+df)
    if d is not None and b[d]=='.':res.append(sq(i)+sq(d))
 return res
def ev(b,t):
 f=[];mat=0
 for i in range(32):
  p=b[i]
  if p=='.':f.extend([0,0,0,0])
  else:
   io=(p.lower()==t);ik=p.isupper()
   it=(0 if io else 2)+(1 if ik else 0)
   x=[0,0,0,0];x[it]=1;f.extend(x)
   val=300 if ik else 100;mat+=val if io else -val
 h=[max(0.0,min(1.0,b1[j]+sum(W1[j][k]*f[k] for k in range(128))/sc)) for j in range(6)]
 return int(mat + (b2+sum(W2[j]*h[j] for j in range(6)))*sc*2.0)
N=0
def ab(b,t,d,a,bt):
 global N;N+=1
 if d==0:return ev(b,t)
 ms=gen(b,t)
 if not ms:return-10000
 best=-1e9
 for m in sorted(ms,key=len,reverse=True):
  s=-ab(apply(b,m),'w' if t=='b' else 'b',d-1,-bt,-a)
  if s>best:best=s
  if s>a:a=s
  if a>=bt:break
 return best
def choose(b_str,legal):
 global N;N=0;t=b_str[idx(legal[0][:2])].lower();bm=legal[0]
 for d in range(1,15):
  cb=-2e9;tm=bm
  for m in sorted(legal,key=len,reverse=True):
   s=-ab(apply(b_str,m),'w' if t=='b' else 'b',d-1,-2e9,-cb)
   if s>cb:cb=s;tm=m
  bm=tm
  if N>8000:break
 return bm
if __name__=='__main__':
 E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(0)
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=post("/move",{ "game":g["game"],"move":choose(g["position"].split()[0],g["legal_moves"]) })
