import json,re,collections,random
MAP={0x657:0x8F0,0x65E:0x8F1,0x656:0x8F2}
MARKS=re.compile('[\u064B-\u065F\u0670\u06D6-\u06ED\u08F0-\u08F2\u0640]')
def strip(w):
    w=MARKS.sub('',w); w=re.sub('[ٱأإآ]','ا',w); return w.replace('ى','ي')
allq=json.load(open('/tmp/q/x/package/dist/quran.json'))
cnt=collections.Counter()
for ch in allq:
    for v in ch['verses']:
        for w in v['text'].translate(MAP).split():
            if len(strip(w))>=2: cnt[w]+=1
forms={}
for w,n in cnt.items():
    k=strip(w)
    if k not in forms or cnt[forms[k]]<n: forms[k]=w   # one spelling per skeleton
cands=list(forms.items())
j=json.load(open('juz30.json'))
targets=sorted({w for s in j for v in s['v'] for w in v.split()})
def lastmark(w):
    m=[c for c in w if MARKS.match(c)]; return m[-1] if m else ''
out={}
for t in targets:
    A=strip(t)
    if len(A)<2: continue
    sc=[]
    for C,w in cands:
        if C==A: continue
        d=abs(len(C)-len(A))
        if d>2: continue
        if C.endswith(A) or A.endswith(C):  # same word with a prefix like و/ف
            if abs(len(C)-len(A))<=2: continue
        s=(3 if d==0 else 2 if d==1 else 0)
        s+=4 if C[-2:]==A[-2:] else 2 if C[-1]==A[-1] else 0
        s+=2 if C[0]==A[0] else 0
        s+=1 if C[:2]==A[:2] else 0
        s+=2 if lastmark(w)==lastmark(t) else 0
        # shared letters (root-ish similarity)
        s+=min(len(set(C)&set(A)),4)*0.5
        sc.append((s+random.random()*0.4,w))
    sc.sort(reverse=True)
    out[strip(t)]=[w for _,w in sc[:6]]
vocab=sorted({w for v in out.values() for w in v})
vi={w:i for i,w in enumerate(vocab)}
data={'v':vocab,'d':{k:[vi[w] for w in v] for k,v in out.items()}}
s=json.dumps(data,ensure_ascii=False,separators=(',',':'))
open('dis.json','w').write(s)
print(len(targets),len(vocab),len(s.encode()))
for t in ['يَرَهُۥ','أَحَدُۢ','زِلۡزَالَهَا','ٱلصَّمَدُ','ٱلۡفَلَقِ','خَيۡرٗا','تَعۡلَمُونَ']:
    print(t,out.get(strip(t)))
