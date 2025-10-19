from collections import deque
L=len
def a(l,v):l.append(v)
def b(l,v):l.appendleft(v)
def vo(D):
 if isinstance(D,list):return D.pop()
 elif isinstance(D,deque):return D.popleft()
 else: raise NotImplementedError
C=[
"밤밣따빠밣밟따뿌",
"빠맣파빨받밤뚜뭏",
"돋밬탕빠맣붏두붇",
"볻뫃박발뚷투뭏붖",
"뫃도뫃희멓뭏뭏붘",
"뫃봌토범더벌뿌뚜",
"뽑뽀멓멓더벓뻐뚠",
"뽀덩벐멓뻐덕더벅"]
nC = max(map(lambda x:L(x), C))
C = [*map(lambda x:list(f"{x:<{nC}}"), C)]
J=[1,0]
pR=pC=0
nR=L(C)
nC=L(C[0])
h3s=" ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ"
Ds={c:[]for c in h3s}
Ds["ㅇ"]=deque()
Ds["ㅎ"]=None
D=Ds[" "]
H={" ":0,"ㄱ":2,"ㄲ":4,"ㄳ":4,"ㄴ":2,"ㄵ":5,"ㄶ":5,"ㄷ":3,"ㄹ":5,"ㄺ":7,"ㄻ":9,"ㄼ":9,"ㄽ":7,"ㄾ":9,"ㄿ":9,"ㅀ":8,"ㅁ":4,"ㅂ":4,"ㅄ":6,"ㅅ":2,"ㅆ":4,"ㅈ":3,"ㅊ":4,"ㅋ":3,"ㅌ":4,"ㅍ":4}
while 1:
 R=0
 cc=C[pR][pC]
 if ord("가")<=ord(cc)<=ord("힣"):
  N=ord(cc)-ord("가")
  q,w,e,s,t,u,x="ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"[N//28//21],"ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ"[N//28%21],h3s[N%28],"elif ","else:","\n if L(D)",'q=="'
  exec(rf'''if q in"ㄷㅌㄸㄴㄹ":{u}>1:
  f=vo(D);s=vo(D)
  if {x}ㄷ":a(D,s+f)
  {s+x}ㄸ":a(D,s*f)
  {s+x}ㅌ":a(D,s-f)
  {s+x}ㄴ":a(D,s//f)
  {t}a(D,s%f)
 {t}R=1
{s+x}ㅁ":{u}:
  v=vo(D)
  if e=="ㅇ":print(v,end="")
  {s}e=="ㅎ":print(chr(v),end="")
  {t}pass
 {t}R=1
{s+x}ㅃ":{u}:
  if isinstance(D,deque):v=vo(D);b(D,v);b(D,v)
  {t}v=vo(D);a(D,v);a(D,v)
 {t}R=1
{s+x}ㅊ":{u}:
  v=vo(D)
  if v:pass
  {t}R=1
 {t}R=1
{s+x}ㅆ":{u}:v=vo(D);a(Ds[e],v)
 {t}R=1
{s+x}ㅍ":{u}>1:
  if isinstance(D,deque):l=D.popleft();r=D.pop();a(D,l);b(D,r)
  {t}f=D.pop();s=D.pop();a(D,f);a(D,s)
 {t}R=1
{s+x}ㅅ":D=Ds[e]
{s+x}ㅈ":{u}>1:
  f=vo(D);s=vo(D)
  if s>=f:a(D,1)
  {t}a(D,0)
 {t}R=1
{s+x}ㅂ":
 if e=="ㅇ":v=int(input())
 {s}e=="ㅎ":v=ord(input())
 {t}v=H[e]
 a(D,v)
{s+x}ㅎ":{u}:v=vo(D);exit(v)
 {t}exit(0)
{t}pass''')
  try:J={"ㅏ":[0,1],"ㅓ":[0,-1],"ㅗ":[-1,0],"ㅜ":[1,0],"ㅑ":[2,0],"ㅕ":[-2,0],"ㅛ":[-2,0],"ㅠ":[2,0],"ㅡ":[-J[0],J[1]],"ㅣ":[J[0],-J[1]],"ㅢ":[-J[0],-J[1]]}[w]
  except KeyError:pass
  if R:J[0]*=-1;J[1]*=-1
 pR+=J[0];pC+=J[1]
 if pR>=nR:pR=0
 if pR<0:pR=nR-1
 if pC>=nC:pC=0
 if pC<0:pC=nC-1