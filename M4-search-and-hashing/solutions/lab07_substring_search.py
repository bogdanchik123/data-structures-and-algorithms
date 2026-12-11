"""ЛР-07. Наивный поиск, КМП, Рабин—Карп, Бойер—Мур (bad+good suffix)."""
from __future__ import annotations

def naive_search(text,pattern):
    if pattern=="":return list(range(len(text)+1)),0
    found=[];cmp=0;m=len(pattern)
    for i in range(len(text)-m+1):
        j=0
        while j<m:
            cmp+=1
            if text[i+j]!=pattern[j]:break
            j+=1
        if j==m:found.append(i)
    return found,cmp

def prefix_function(p):
    pi=[0]*len(p);j=0
    for i in range(1,len(p)):
        while j and p[i]!=p[j]:j=pi[j-1]
        if p[i]==p[j]:j+=1
        pi[i]=j
    return pi

def kmp_search(text,pattern):
    if not pattern:return list(range(len(text)+1)),0
    pi=prefix_function(pattern);j=0;found=[];cmp=0
    for i,ch in enumerate(text):
        matched = False
        while j:
            cmp+=1
            if ch==pattern[j]:
                matched = True
                break
            j=pi[j-1]
        if j == 0:
            cmp+=1
            if ch==pattern[0]:
                j=1
        elif matched:
            j+=1
        if j==len(pattern):found.append(i-len(pattern)+1);j=pi[j-1]
    return found,cmp

def rabin_karp(text,pattern,base=257,mod=1_000_000_007):
    n,m=len(text),len(pattern)
    if m==0:return list(range(n+1)),0
    if m>n:return [],0
    high=pow(base,m-1,mod);ph=th=0
    for i in range(m):ph=(ph*base+ord(pattern[i]))%mod;th=(th*base+ord(text[i]))%mod
    found=[];cmp=0
    for start in range(n-m+1):
        if ph==th:
            match=True
            for j in range(m):
                cmp+=1
                if text[start+j]!=pattern[j]:match=False;break
            if match:found.append(start)
        if start<n-m:th=(base*(th-ord(text[start])*high)+ord(text[start+m]))%mod
    return found,cmp

def _good_suffix_shifts(p):
    m=len(p);shift=[0]*(m+1);bpos=[0]*(m+1);i=m;j=m+1;bpos[i]=j
    while i>0:
        while j<=m and p[i-1]!=p[j-1]:
            if shift[j]==0:shift[j]=j-i
            j=bpos[j]
        i-=1;j-=1;bpos[i]=j
    j=bpos[0]
    for i in range(m+1):
        if shift[i]==0:shift[i]=j
        if i==j:j=bpos[j]
    return shift

def boyer_moore_search(text,pattern):
    n,m=len(text),len(pattern)
    if m==0:return list(range(n+1)),0
    if m>n:return [],0
    last={ch:i for i,ch in enumerate(pattern)}
    gs=_good_suffix_shifts(pattern)
    found=[];cmp=0;s=0
    while s<=n-m:
        j=m-1
        while j>=0:
            cmp+=1
            if pattern[j]!=text[s+j]:break
            j-=1
        if j<0:
            found.append(s);s+=gs[0]
        else:
            bad=j-last.get(text[s+j],-1)
            good=gs[j+1]
            s+=max(1,bad,good)
    return found,cmp

def self_check():
    samples=[("",""),("abc",""),("aaaaa","aaa"),("abababab","abab"),("mississippi","issi"),
             ("abcde","xyz"),("a"*100,"a"*8),("abacababcabacaba","abacaba")]
    for text,pat in samples:
        expected=[i for i in range(len(text)-len(pat)+1) if text.startswith(pat,i)] if pat else list(range(len(text)+1))
        for fn in (naive_search,kmp_search,rabin_karp,boyer_moore_search):
            got,_=fn(text,pat)
            if got!=expected:raise RuntimeError(f"{fn.__name__} {text=} {pat=} {got=} {expected=}")
    import random
    rng=random.Random(40)
    for _ in range(1000):
        text="".join(rng.choice("abcde") for _ in range(rng.randrange(80)))
        pat="".join(rng.choice("abcde") for _ in range(rng.randrange(1,12)))
        expected=naive_search(text,pat)[0]
        for fn in (kmp_search,rabin_karp,boyer_moore_search):
            if fn(text,pat)[0]!=expected:raise RuntimeError(f"random {fn.__name__}")
    # Deliberately tiny modulus to force hash collisions; verification must prevent false hits.
    for text,pat in [("zzabzz","ab"),("aaaaab","aaab"),("ababxabab","abab")]:
        if rabin_karp(text,pat,base=2,mod=3)[0]!=naive_search(text,pat)[0]:raise RuntimeError("collision handling")
    return "OK"
if __name__=="__main__":print("variant=10 seed=40",self_check())
