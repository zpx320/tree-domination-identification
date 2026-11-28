from response import *
def partitions(with_phi):
    domain=live+[-1]
    def classify(keys):
        table={};return {i:table.setdefault(k,len(table)) for i,k in zip(domain,keys)}
    col=classify([(i==-1,i in roots,ph.get(i) if with_phi else None) for i in domain])
    counts=[len(set(col.values()))]
    while True:
        new=classify([(col[i],col.get(op(i),col[-1]),tuple(col.get(op(i,k),col[-1]) for k in live)) for i in domain])
        if new==col:return counts,col
        counts.append(len(set(new.values())));col=new
if __name__=='__main__':
 for b in (False,True):print(b,partitions(b)[0])
