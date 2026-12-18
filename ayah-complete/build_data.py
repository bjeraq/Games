import json
MAP={0x657:0x8F0,0x65E:0x8F1,0x656:0x8F2}
out=[]
for s in range(1,115):
    d=json.load(open(f'/tmp/q/x/package/dist/chapters/{s}.json'))
    out.append({"n":s,"name":d["name"],"v":[v["text"].translate(MAP) for v in d["verses"]]})
JUZ=[[1,1],[2,142],[2,253],[3,93],[4,24],[4,148],[5,82],[6,111],[7,88],[8,41],[9,93],[11,6],[12,53],[15,1],[17,1],[18,75],[21,1],[23,1],[25,21],[27,56],[29,46],[33,31],[36,28],[39,32],[41,47],[46,1],[51,31],[58,1],[67,1],[78,1]]
assert sum(len(s['v']) for s in out)==6236
open('quran.js','w').write('const Q='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\nconst JUZ='+json.dumps(JUZ)+';\n')
