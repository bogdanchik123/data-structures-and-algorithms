"""ЛР-08. Хеш-таблица с отдельными цепочками и rehash при alpha>0.75."""
from __future__ import annotations
import random

class HashTable:
    def __init__(self,capacity=8):
        if capacity<1:raise ValueError("capacity must be positive")
        self._buckets=[[] for _ in range(capacity)];self._size=0
    @staticmethod
    def hash_key(key):
        if not isinstance(key,str):raise TypeError("string keys required")
        h=0
        for ch in key:h=(h*31+ord(ch))&0xFFFFFFFF
        return h
    def _index(self,key):return self.hash_key(key)%len(self._buckets)
    def __len__(self):return self._size
    @property
    def capacity(self):return len(self._buckets)
    @property
    def load_factor(self):return self._size/len(self._buckets)
    def put(self,key,value):
        bucket=self._buckets[self._index(key)]
        for i,(k,_) in enumerate(bucket):
            if k==key:bucket[i]=(key,value);return
        bucket.append((key,value));self._size+=1
        if self.load_factor>0.75:self._rehash(len(self._buckets)*2)
    def get(self,key,default=None):
        for k,v in self._buckets[self._index(key)]:
            if k==key:return v
        return default
    def delete(self,key):
        bucket=self._buckets[self._index(key)]
        for i,(k,_) in enumerate(bucket):
            if k==key:del bucket[i];self._size-=1;return True
        return False
    def _rehash(self,new_capacity):
        old=self._buckets;self._buckets=[[] for _ in range(new_capacity)]
        for bucket in old:
            for key,value in bucket:self._buckets[self._index(key)].append((key,value))
    def items(self):
        for bucket in self._buckets:
            yield from bucket
    def validate(self):
        count=0;seen=set()
        for i,bucket in enumerate(self._buckets):
            for key,_ in bucket:
                if self._index(key)!=i or key in seen:return False
                seen.add(key);count+=1
        return count==self._size

def first_char_hash(key):
    return ord(key[0]) if key else 0

def self_check():
    rng=random.Random(40);table=HashTable();ref={}
    for _ in range(10000):
        key=f"user_{rng.randrange(500):04d}";op=rng.randrange(3)
        if op==0:
            value=rng.randrange(100000);table.put(key,value);ref[key]=value
        elif op==1:
            if table.delete(key)!=(key in ref):raise RuntimeError("delete")
            ref.pop(key,None)
        else:
            if table.get(key)!=ref.get(key):raise RuntimeError("get")
        if len(table)!=len(ref) or not table.validate():raise RuntimeError("hash invariant")
    for k,v in ref.items():
        if table.get(k)!=v:raise RuntimeError("rehash lost entry")
    return "OK"
if __name__=="__main__":print("variant=10 seed=40",self_check())
