class WordDictionary:

    def __init__(self):
        self.hm = {}

    def addWord(self, word: str) -> None:
        node = self.hm
        for char in word:
            if char not in node:
                node[char] = {}
            node = node[char]
        node['#'] = True

    def search(self, word: str) -> bool:
        def find(index,node):
            if index == len(word):
                return '#' in node
            if word[index] == ".":
                for key in node.keys():
                    if key == '#':
                        continue
                    res = find(index+1,node[key])
                    if res:
                        return True
            if word[index] not in node:
                return False
            return find(index+1,node[word[index]])
        return find(0,self.hm)
            




# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)