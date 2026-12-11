"""ЛР-06. Линейный, бинарный и интерполяционный поиск."""
from __future__ import annotations
import bisect, random

def linear_search(a,key):
    comparisons=0
    for i,value in enumerate(a):
        comparisons+=1
        if value==key:return i,comparisons
    return -1,comparisons

def binary_search(a,key):
    # Lower-bound variant returns the first matching index, like list.index.
    lo,hi=0,len(a);comparisons=0
    while lo<hi:
        mid=(lo+hi)//2;comparisons+=1
        if a[mid]<key:lo=mid+1
        else:hi=mid
    if lo<len(a):
        comparisons+=1
        if a[lo]==key:return lo,comparisons
    return -1,comparisons

def interpolation_search(a,key):
    lo,hi=0,len(a)-1;comparisons=0;answer=-1
    while lo<=hi and a[lo]<=key<=a[hi]:
        if a[lo]==a[hi]:
            comparisons+=1
            if a[lo]==key:answer=lo
            break
        pos=lo+((key-a[lo])*(hi-lo))//(a[hi]-a[lo])
        pos=max(lo,min(pos,hi));comparisons+=1
        if a[pos]<key:lo=pos+1
        else:
            if a[pos]==key:answer=pos
            hi=pos-1
    return answer,comparisons

def self_check():
    rng=random.Random(40)
    cases=[[],[1],[1,2,3,4],[-5,-1,0,8,20],[7]*10]
    cases += [sorted(rng.randrange(-100,101) for _ in range(rng.randrange(100))) for _ in range(200)]
    for a in cases:
        keys=set(a)|{-101,101,0}
        for key in keys:
            expected=bisect.bisect_left(a,key)
            idx=expected if expected<len(a) and a[expected]==key else -1
            for fn in (linear_search,binary_search,interpolation_search):
                got,_=fn(a,key)
                if got!=idx:raise RuntimeError(f"{fn.__name__} {a=} {key=} {got=} {idx=}")
    return "OK"
if __name__=="__main__":print("variant=10 seed=40",self_check())
