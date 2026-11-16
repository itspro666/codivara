import assert from 'node:assert/strict';

const orders = [{ id: 'a', total: 12 }, { id: 'b', total: 5 }, { id: 'c', total: 12 }];
const byId = new Map(orders.map((order) => [order.id, order]));
const totals = orders.filter((order) => order.total >= 10).map((order) => order.total);
const uniqueTotals = new Set(totals);
const sum = [...uniqueTotals].reduce((acc, value) => acc + value, 0);
assert.equal(byId.get('b').total, 5);
assert.deepEqual(totals, [12, 12]);
assert.deepEqual([...uniqueTotals], [12]);
assert.equal(sum, 12);
console.log('orders=3; qualifying=2; unique-total=12');
