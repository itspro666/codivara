class Node:
    def __init__(self,v,l=None,r=None): self.v,self.l,self.r=v,l,r
def pre(n,o):
    if n:o.append(n.v);pre(n.l,o);pre(n.r,o)
def ino(n,o):
    if n:ino(n.l,o);o.append(n.v);ino(n.r,o)
def post(n,o):
    if n:post(n.l,o);post(n.r,o);o.append(n.v)
r=Node(1,Node(2,Node(4),Node(5)),Node(3))
for walk in (pre,ino,post):
 out=[];walk(r,out);print(*out)
