#!/usr/bin/env python3
"""fzselect - Fuzzy select from stdin. Zero deps."""
import sys
def score(query,item):
    q=query.lower();s=item.lower();qi=0;sc=0
    for i,c in enumerate(s):
        if qi<len(q) and c==q[qi]:sc+=1;qi+=1
    return sc if qi==len(q) else 0
def main():
    query=sys.argv[1] if len(sys.argv)>1 else ''
    items=[l.strip() for l in sys.stdin if l.strip()]
    if query:
        scored=[(score(query,i),i) for i in items]
        scored=[x for x in scored if x[0]>0]
        scored.sort(key=lambda x:-x[0])
        for s,i in scored[:20]:print(i)
    else:[print(i) for i in items]
if __name__=='__main__':main()
