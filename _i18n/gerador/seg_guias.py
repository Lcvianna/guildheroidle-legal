import sys,re,json; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); sys.dont_write_bytecode=True
from guias import GU
SP=re.compile(r'<(?:/?(?:p|h2|ul|ol|li|table|thead|tbody|tr|th|td|div)(?: [^>]*)?)>')
def segs():
    out=[]
    for g in GU:
        for t in [g[1],g[2]]+[x.strip() for x in SP.split(''.join(g[5:]))]:
            if t and re.search('[A-Za-zÀ-ú]{2}',t) and t not in out: out.append(t)
    return out
if __name__=='__main__':
    S=segs(); json.dump(S,open('/tmp/segs.json','w'),ensure_ascii=False); print(len(S),sum(len(s.split()) for s in S))
    for i,s in enumerate(S): print(i,s)
