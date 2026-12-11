"""ЛР-03. Простые сортировки и рандомизированный QuickSort."""
from __future__ import annotations
import random

def bubble_sort(a, *, key=lambda x:x):
    out=list(a); cmp=swaps=0
    for end in range(len(out)-1,0,-1):
        changed=False
        for i in range(end):
            cmp+=1
            if key(out[i])>key(out[i+1]): out[i],out[i+1]=out[i+1],out[i]; swaps+=1; changed=True
        if not changed: break
    return out,{"comparisons":cmp,"moves":3*swaps,"swaps":swaps}

def insertion_sort(a, *, key=lambda x:x):
    out=list(a); cmp=moves=0
    for i in range(1,len(out)):
        item=out[i]; j=i-1
        while j>=0:
            cmp+=1
            if key(out[j])>key(item): out[j+1]=out[j]; moves+=1; j-=1
            else: break
        out[j+1]=item; moves+=1
    return out,{"comparisons":cmp,"moves":moves,"swaps":0}

def selection_sort(a, *, key=lambda x:x):
    out=list(a); cmp=moves=swaps=0
    for i in range(len(out)-1):
        m=i
        for j in range(i+1,len(out)):
            cmp+=1
            if key(out[j])<key(out[m]):m=j
        if m!=i: out[i],out[m]=out[m],out[i]; swaps+=1; moves+=3
    return out,{"comparisons":cmp,"moves":moves,"swaps":swaps}

def quick_sort(a, *, key=lambda x:x, seed=40):
    out=list(a); rng=random.Random(seed); cmp=moves=0
    # Explicit stack avoids Python recursion overflow on adversarial input.
    stack=[(0,len(out)-1)]
    while stack:
        lo,hi=stack.pop()
        if hi-lo<16:
            for i in range(lo+1,hi+1):
                item=out[i]; j=i-1
                while j>=lo:
                    cmp+=1
                    if key(out[j])>key(item):out[j+1]=out[j];moves+=1;j-=1
                    else:break
                out[j+1]=item;moves+=1
            continue
        pivot=key(out[rng.randrange(lo,hi+1)])
        i,j=lo,hi
        while i<=j:
            while i<=hi:
                cmp+=1
                if key(out[i])<pivot:i+=1
                else:break
            while j>=lo:
                cmp+=1
                if key(out[j])>pivot:j-=1
                else:break
            if i<=j: out[i],out[j]=out[j],out[i];moves+=3;i+=1;j-=1
        # Push larger first so smaller is processed next (bounded stack).
        left=(lo,j); right=(i,hi)
        if left[1]-left[0] > right[1]-right[0]:
            if left[0]<left[1]:stack.append(left)
            if right[0]<right[1]:stack.append(right)
        else:
            if right[0]<right[1]:stack.append(right)
            if left[0]<left[1]:stack.append(left)
    return out,{"comparisons":cmp,"moves":moves,"swaps":moves//3}
def self_check():
    rng=random.Random(40); funcs=(bubble_sort,insertion_sort,selection_sort,quick_sort)
    samples=[[],[1],[2,1],[4,4,4],list(range(30)),list(range(30,-1,-1))]
    samples += [[rng.randrange(-20,21) for _ in range(rng.randrange(50))] for _ in range(300)]
    for a in samples:
        for fn in funcs:
            result,_=fn(a)
            if result!=sorted(a):raise RuntimeError(f"{fn.__name__} failed: {a}")
    tagged=[(2,"a"),(1,"x"),(2,"b"),(1,"y")]
    stable=[bubble_sort,insertion_sort]
    for fn in stable:
        out,_=fn(tagged,key=lambda x:x[0])
        if out!=[(1,"x"),(1,"y"),(2,"a"),(2,"b")]:raise RuntimeError("stability")
    return "OK"
if __name__=="__main__":print("variant=10 seed=40",self_check())
