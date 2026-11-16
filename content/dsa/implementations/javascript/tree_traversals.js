class Node { constructor(v,l=null,r=null){this.v=v;this.l=l;this.r=r;} }
function pre(n,o){if(n){o.push(n.v);pre(n.l,o);pre(n.r,o);}}function ino(n,o){if(n){ino(n.l,o);o.push(n.v);ino(n.r,o);}}function post(n,o){if(n){post(n.l,o);post(n.r,o);o.push(n.v);}}
const root=new Node(1,new Node(2,new Node(4),new Node(5)),new Node(3));for(const walk of [pre,ino,post]){const out=[];walk(root,out);console.log(out.join(' '));}
