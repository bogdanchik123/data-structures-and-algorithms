"""ЛР-05. Бинарное дерево поиска."""
from __future__ import annotations
from collections import deque
import random

class _Node:
    __slots__=("key","left","right")
    def __init__(self,key):self.key=key;self.left=None;self.right=None

class BST:
    def __init__(self):self.root=None;self._size=0
    def __len__(self):return self._size
    def insert(self,key):
        if self.root is None:self.root=_Node(key);self._size=1;return True
        node=self.root
        while True:
            if key==node.key:return False
            if key<node.key:
                if node.left is None:node.left=_Node(key);self._size+=1;return True
                node=node.left
            else:
                if node.right is None:node.right=_Node(key);self._size+=1;return True
                node=node.right
    def search(self,key):
        node=self.root
        while node:
            if key==node.key:return True
            node=node.left if key<node.key else node.right
        return False
    def delete(self,key):
        parent=None;node=self.root
        while node and node.key!=key:
            parent=node;node=node.left if key<node.key else node.right
        if node is None:return False
        if node.left and node.right:
            succ_parent=node;succ=node.right
            while succ.left:succ_parent=succ;succ=succ.left
            node.key=succ.key;parent=succ_parent;node=succ
        child=node.left if node.left else node.right
        if parent is None:self.root=child
        elif parent.left is node:parent.left=child
        else:parent.right=child
        self._size-=1;return True
    def inorder(self):
        out=[]
        def walk(n):
            if n:walk(n.left);out.append(n.key);walk(n.right)
        walk(self.root);return out
    def preorder(self):
        out=[]
        def walk(n):
            if n:out.append(n.key);walk(n.left);walk(n.right)
        walk(self.root);return out
    def postorder(self):
        out=[]
        def walk(n):
            if n:walk(n.left);walk(n.right);out.append(n.key)
        walk(self.root);return out
    def levelorder(self):
        if not self.root:return []
        out=[];q=deque([self.root])
        while q:
            n=q.popleft();out.append(n.key)
            if n.left:q.append(n.left)
            if n.right:q.append(n.right)
        return out
    def height(self):
        if not self.root:return -1
        maximum=-1;stack=[(self.root,0)]
        while stack:
            n,d=stack.pop();maximum=max(maximum,d)
            if n.left:stack.append((n.left,d+1))
            if n.right:stack.append((n.right,d+1))
        return maximum
    def average_depth(self):
        if not self.root:return 0.0
        total=count=0;stack=[(self.root,0)]
        while stack:
            n,d=stack.pop();total+=d;count+=1
            if n.left:stack.append((n.left,d+1))
            if n.right:stack.append((n.right,d+1))
        return total/count
    def validate(self):
        stack=[(self.root,None,None)] if self.root else []
        count=0
        while stack:
            n,lo,hi=stack.pop();count+=1
            if lo is not None and not lo<n.key:return False
            if hi is not None and not n.key<hi:return False
            if n.left:stack.append((n.left,lo,n.key))
            if n.right:stack.append((n.right,n.key,hi))
        return count==self._size and self.inorder()==sorted(self.inorder())

def self_check():
    rng=random.Random(40);tree=BST();ref=set()
    for _ in range(5000):
        x=rng.randrange(300);op=rng.randrange(3)
        if op==0:
            if tree.insert(x)!=(x not in ref):raise RuntimeError("insert")
            ref.add(x)
        elif op==1:
            if tree.delete(x)!=(x in ref):raise RuntimeError("delete")
            ref.discard(x)
        elif tree.search(x)!=(x in ref):raise RuntimeError("search")
        if tree.inorder()!=sorted(ref) or not tree.validate() or len(tree)!=len(ref):raise RuntimeError("BST invariant")
    t=BST()
    for i in range(20):t.insert(i)
    if t.height()!=19 or abs(t.average_depth()-9.5)>1e-9:raise RuntimeError("degenerate metrics")
    return "OK"
if __name__=="__main__":print("variant=10 seed=40",self_check())
