const values=[64,25,12,22,11];
for(let i=0;i<values.length;i++){let min=i;for(let j=i+1;j<values.length;j++)if(values[j]<values[min])min=j;[values[i],values[min]]=[values[min],values[i]];}
console.log(values.join(' '));
