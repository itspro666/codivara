class Node { constructor(v, l = null, r = null) { this.v = v; this.l = l; this.r = r; } }
function height(n) { return n ? 1 + Math.max(height(n.l), height(n.r)) : 0; }
function leaves(n) { return !n ? 0 : (!n.l && !n.r ? 1 : leaves(n.l) + leaves(n.r)); }
const root = new Node(1, new Node(2, new Node(4), new Node(5)), new Node(3));
console.log(height(root), leaves(root));
