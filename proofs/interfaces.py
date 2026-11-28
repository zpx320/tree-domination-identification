from critical import *
from collections import Counter
def export():
    N,idx,E=closure();cols={};data={}
    for mode in ('K','KZ'):
        rows=[];ids={}
        def read(x):
            z=category(x)
            return z=='K' if mode=='K' else z
        for x in N:
            r=tuple(read(glue(x,y)) for y in N)
            rows.append(ids.setdefault(r,len(ids)))
        tab={};answers={};null=rows[idx[pack(dead,2,0,False)]]
        for i,x in enumerate(N):assert answers.setdefault(rows[i],read(x))==read(x)
        for ix,o in E:
            lhs=tuple(sorted(rows[i] for i in ix))
            assert tab.setdefault(lhs,rows[o])==rows[o]
        good=[(ix,y) for ix,y in tab.items() if y!=null]
        print(mode,len(ids),Counter(answers.values()),Counter(len(ix) for ix,y in good),null)
        data[mode]=dict(atom=rows[0],null=null,classes=rows,accept=answers,rules=sorted(good))
    return dict(states=N,**data)
if __name__=='__main__':
    import sys
    path=Path(__file__).with_name('critical_grammar.json');data=json.dumps(export())
    if '--check' in sys.argv:assert path.read_text()==data
    else:path.write_text(data)
