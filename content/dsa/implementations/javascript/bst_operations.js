class Node { constructor(value) { this.value = value; this.left = null; this.right = null; } }
function insert(node, value) { if (!node) return new Node(value); if (value < node.value) node.left = insert(node.left, value); else if (value > node.value) node.right = insert(node.right, value); return node; }
function inorder(node, out = []) { if (node) { inorder(node.left, out); out.push(node.value); inorder(node.right, out); } return out; }
function contains(node, value) { while (node) { if (node.value === value) return true; node = value < node.value ? node.left : node.right; } return false; }
let root = null; for (const value of [5,3,7,2,4,6,8]) root = insert(root, value);
console.log(inorder(root).join(' ')); console.log(contains(root, 6) ? 'true' : 'false');
