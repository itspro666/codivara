class Node { constructor(value) { this.value = value; this.next = null; } }
const head = new Node(10);
head.next = new Node(20);
head.next.next = new Node(30);
const values = [];
for (let current = head; current !== null; current = current.next) values.push(current.value);
console.log(values.join(' '));
