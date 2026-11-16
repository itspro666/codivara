class Trie:
    def __init__(self): self.root = {}
    def insert(self, word):
        node=self.root
        for char in word: node=node.setdefault(char,{})
        node['#']=True
    def search(self, word):
        node=self.root
        for char in word:
            if char not in node:return False
            node=node[char]
        return '#' in node
    def starts_with(self, prefix):
        node=self.root
        for char in prefix:
            if char not in node:return False
            node=node[char]
        return True
t=Trie()
for word in ('cat','car','dog'):t.insert(word)
print('YES' if t.search('cat') else 'NO')
print('YES' if t.search('cap') else 'NO')
print('YES' if t.starts_with('ca') else 'NO')
