import json,re,unicodedata
out=[]
for s in range(78,115):
    d=json.load(open(f'/tmp/q/x/package/dist/chapters/{s}.json'))
    out.append({"n":s,"name":d["name"],"v":[v["text"].translate({0x657:0x8F0,0x65E:0x8F1,0x656:0x8F2}) for v in d["verses"]]})
odd=set()
for s in out:
    for v in s["v"]:
        for w in v.split():
            if not any(unicodedata.category(c)=='Lo' for c in w): odd.add(w)
print("odd tokens:",odd)
print(sum(len(s["v"]) for s in out),"verses")
json.dump(out,open('juz30.json','w'),ensure_ascii=False,separators=(',',':'))
