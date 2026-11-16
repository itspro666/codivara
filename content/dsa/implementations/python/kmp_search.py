text = 'ababcabcabababd'; pattern = 'ababd'
def prefix(p):
    pi=[0]*len(p);j=0
    for i in range(1,len(p)):
        while j and p[i]!=p[j]: j=pi[j-1]
        if p[i]==p[j]: j+=1
        pi[i]=j
    return pi
pi=prefix(pattern);j=0;found=-1
for i,ch in enumerate(text):
    while j and ch!=pattern[j]: j=pi[j-1]
    if ch==pattern[j]: j+=1
    if j==len(pattern): found=i-j+1;break
print(found)
