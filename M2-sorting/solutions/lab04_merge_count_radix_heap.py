"""ЛР-04. MergeSort, CountingSort, RadixSort LSD, HeapSort."""
from __future__ import annotations
import random

def merge_sort(a, *, key=lambda x:x):
    out=list(a); n=len(out); tmp=[None]*n
    width=1
    while width<n:
        for start in range(0,n,2*width):
            mid=min(start+width,n); end=min(start+2*width,n); i,j,k=start,mid,start
            while i<mid and j<end:
                if key(out[i])<=key(out[j]):tmp[k]=out[i];i+=1
                else:tmp[k]=out[j];j+=1
                k+=1
            while i<mid:tmp[k]=out[i];i+=1;k+=1
            while j<end:tmp[k]=out[j];j+=1;k+=1
        out,tmp=tmp,out
        width*=2
    return out

def counting_sort(a):
    if not a:return []
    if any(not isinstance(x,int) for x in a):raise TypeError("integer keys required")
    lo,hi=min(a),max(a); counts=[0]*(hi-lo+1)
    for x in a:counts[x-lo]+=1
    total=0
    for i,c in enumerate(counts):counts[i]=total;total+=c
    out=[0]*len(a)
    for x in a:
        idx=x-lo;out[counts[idx]]=x;counts[idx]+=1
    return out

def counting_sort_by_digit(a, exp, base=10):
    counts=[0]*base
    for x in a:counts[(x//exp)%base]+=1
    for i in range(1,base):counts[i]+=counts[i-1]
    out=[0]*len(a)
    for x in reversed(a):
        d=(x//exp)%base;counts[d]-=1;out[counts[d]]=x
    return out

def radix_sort(a):
    if not a:return []
    if any(not isinstance(x,int) for x in a):raise TypeError("integer keys required")
    # Offset handles negative values while preserving order.
    lo=min(a); shifted=[x-lo for x in a]; maximum=max(shifted); exp=1
    while maximum//exp:
        shifted=counting_sort_by_digit(shifted,exp);exp*=10
    return [x+lo for x in shifted]

def heap_sort(a):
    out=list(a); n=len(out)
    def sift(root,end):
        while 2*root+1<end:
            child=2*root+1
            if child+1<end and out[child]<out[child+1]:child+=1
            if out[root]>=out[child]:return
            out[root],out[child]=out[child],out[root];root=child
    for root in range(n//2-1,-1,-1):sift(root,n)
    for end in range(n-1,0,-1):
        out[0],out[end]=out[end],out[0];sift(0,end)
    return out

def self_check():
    rng=random.Random(40)
    samples=[[],[1],[-5,0,5,-5],[2]*20,list(range(100)),list(range(100,-1,-1))]
    samples += [[rng.randint(-100,100) for _ in range(rng.randrange(100))] for _ in range(300)]
    for a in samples:
        expected=sorted(a)
        for fn in (merge_sort,counting_sort,radix_sort,heap_sort):
            if fn(a)!=expected:raise RuntimeError(f"{fn.__name__} failed")
    tagged=[(2,"a"),(1,"x"),(2,"b"),(1,"y")]
    if merge_sort(tagged,key=lambda x:x[0])!=[(1,"x"),(1,"y"),(2,"a"),(2,"b")]:raise RuntimeError("merge stability")
    return "OK"
if __name__=="__main__":print("variant=10 seed=40",self_check())
