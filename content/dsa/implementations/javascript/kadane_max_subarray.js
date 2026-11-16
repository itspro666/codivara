const values = [-2,1,-3,4,-1,2,1,-5,4]; let current=values[0], best=values[0];
for(let i=1;i<values.length;i++){current=Math.max(values[i],current+values[i]);best=Math.max(best,current);}
console.log(best);
