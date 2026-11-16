const text='ababcabcabababd', pattern='ababd', pi=Array(pattern.length).fill(0);
for(let i=1,j=0;i<pattern.length;i++){while(j&&pattern[i]!==pattern[j])j=pi[j-1];if(pattern[i]===pattern[j])j++;pi[i]=j;}
let found=-1;for(let i=0,j=0;i<text.length;i++){while(j&&text[i]!==pattern[j])j=pi[j-1];if(text[i]===pattern[j])j++;if(j===pattern.length){found=i-j+1;break;}}
console.log(found);
