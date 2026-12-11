class PrefixTree:

    def __init__(self):
        self.endWith = False
        self.children = [None] * 26
        

    def insert(self, word: str) -> None:
        curr = self
        for c in word:
            cNum = ord(c) - ord('a')
            if curr.children[cNum] == None:
                curr.children[cNum] = PrefixTree()
        
            curr = curr.children[cNum]
        curr.endWith = True
            
    def search(self, word: str) -> bool:
        curr = self

        for c in word:
            cNum = ord(c) - ord('a')
            if curr.children[cNum] == None:
                return False
            curr = curr.children[cNum]
        
        return curr.endWith

    def startsWith(self, prefix: str) -> bool:
        curr = self
        for c in prefix:
            cNum = ord(c) - ord('a')
            if curr.children[cNum] == None:
                return False
            curr = curr.children[cNum]
        
        return True
        
        