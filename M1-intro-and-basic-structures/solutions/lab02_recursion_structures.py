"""ЛР-02. Рекурсия и линейные структуры. Вариант 10, seed=40."""
from __future__ import annotations
from functools import lru_cache
from collections import deque as StdDeque
import random, time, statistics

def factorial(n:int)->int:
    if n<0: raise ValueError("n must be >= 0")
    return 1 if n<2 else n*factorial(n-1)

def fib_naive(n:int, counter:list[int]|None=None)->int:
    if n<0: raise ValueError("n must be >= 0")
    if counter is not None: counter[0]+=1
    if n<2: return n
    return fib_naive(n-1,counter)+fib_naive(n-2,counter)

def fib_memo(n:int, counter:list[int]|None=None)->int:
    if n<0: raise ValueError("n must be >= 0")
    calls=[0]
    @lru_cache(None)
    def f(k):
        calls[0]+=1
        return k if k<2 else f(k-1)+f(k-2)
    result=f(n)
    if counter is not None: counter[0]+=calls[0]
    return result

def hanoi(n:int, source="A", target="C", auxiliary="B")->list[tuple[str,str]]:
    if n<0: raise ValueError("n must be >= 0")
    moves=[]
    def solve(k,a,b,c):
        if k==0:return
        solve(k-1,a,c,b); moves.append((a,b)); solve(k-1,c,b,a)
    solve(n,source,target,auxiliary)
    return moves

class DynamicArray:
    """Массив с удвоением ёмкости; copies считает перенесённые элементы."""
    def __init__(self, capacity=1):
        if capacity<1: capacity=1
        self._data=[None]*capacity; self._size=0; self.copies=0
    def __len__(self): return self._size
    @property
    def capacity(self): return len(self._data)
    def append(self,value):
        if self._size==self.capacity:
            new=[None]*(self.capacity*2)
            for i in range(self._size): new[i]=self._data[i]
            self.copies+=self._size; self._data=new
        self._data[self._size]=value; self._size+=1
    def pop(self):
        if not self._size: raise IndexError("pop from empty DynamicArray")
        self._size-=1; value=self._data[self._size]; self._data[self._size]=None; return value
    def get(self,index):
        if index<0:index+=self._size
        if not 0<=index<self._size: raise IndexError(index)
        return self._data[index]
    def set(self,index,value):
        if index<0:index+=self._size
        if not 0<=index<self._size: raise IndexError(index)
        self._data[index]=value
    def to_list(self): return self._data[:self._size]

class Stack:
    def __init__(self): self._items=DynamicArray()
    def __len__(self): return len(self._items)
    def push(self,x): self._items.append(x)
    def pop(self): return self._items.pop()
    def peek(self):
        if not len(self): raise IndexError("peek from empty stack")
        return self._items.get(-1)

class _Node:
    __slots__=("value","prev","next")
    def __init__(self,value): self.value=value; self.prev=None; self.next=None

class Deque:
    """Двусвязный список с фиктивными sentinel-узлами."""
    def __init__(self):
        self._head=_Node(None); self._tail=_Node(None)
        self._head.next=self._tail; self._tail.prev=self._head; self._size=0
    def __len__(self): return self._size
    def _insert_between(self,x,left,right):
        x.prev=left; x.next=right; left.next=x; right.prev=x; self._size+=1
    def _remove(self,x):
        if self._size==0: raise IndexError("pop from empty deque")
        x.prev.next=x.next; x.next.prev=x.prev; self._size-=1; return x.value
    def push_front(self,x): self._insert_between(_Node(x),self._head,self._head.next)
    def push_back(self,x): self._insert_between(_Node(x),self._tail.prev,self._tail)
    def pop_front(self): return self._remove(self._head.next)
    def pop_back(self): return self._remove(self._tail.prev)
    def to_list(self):
        out=[]; node=self._head.next
        while node is not self._tail: out.append(node.value); node=node.next
        return out

def self_check():
    if factorial(0)!=1 or factorial(6)!=720: raise RuntimeError("factorial")
    c1=[0]; c2=[0]
    if fib_naive(12,c1)!=fib_memo(12,c2) or c1[0]<=c2[0]: raise RuntimeError("fib")
    for n in range(7):
        moves=hanoi(n)
        if len(moves)!=(1<<n)-1: raise RuntimeError("hanoi count")
        pegs={"A":list(range(n,0,-1)),"B":[],"C":[]}
        for a,b in moves:
            disk=pegs[a].pop()
            if pegs[b] and pegs[b][-1]<disk: raise RuntimeError("illegal Hanoi move")
            pegs[b].append(disk)
        if pegs["C"]!=list(range(n,0,-1)): raise RuntimeError("Hanoi final")
    rng=random.Random(40); a=DynamicArray(); ref=[]
    for _ in range(3000):
        if ref and rng.random()<.3:
            if a.pop()!=ref.pop(): raise RuntimeError("array pop")
        else:
            x=rng.randrange(100); a.append(x); ref.append(x)
        if a.to_list()!=ref or len(a)>a.capacity: raise RuntimeError("array invariant")
    s=Stack(); q=[]
    for x in range(100): s.push(x); q.append(x)
    while q:
        if s.pop()!=q.pop(): raise RuntimeError("stack")
    d=Deque(); r=StdDeque()
    for _ in range(2000):
        op=rng.randrange(4)
        if op==0: x=rng.randrange(100); d.push_front(x); r.appendleft(x)
        elif op==1: x=rng.randrange(100); d.push_back(x); r.append(x)
        elif op==2 and r: 
            if d.pop_front()!=r.popleft(): raise RuntimeError("deque front")
        elif op==3 and r:
            if d.pop_back()!=r.pop(): raise RuntimeError("deque back")
        if d.to_list()!=list(r): raise RuntimeError("deque invariant")
    return "OK"
if __name__=="__main__": print("variant=10 seed=40",self_check())
