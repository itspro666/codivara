const values = [2,1,2,4,3], answer = Array(values.length).fill(-1), stack = [];
for (let i=0;i<values.length;i++) { while(stack.length && values[stack.at(-1)]<values[i]) answer[stack.pop()]=values[i]; stack.push(i); }
console.log(answer.join(' '));
