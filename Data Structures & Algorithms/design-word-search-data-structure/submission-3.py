class WordDictionary:

    def __init__(self):
        self.endWith = False
        self.children = [None] * 26
        

    def addWord(self, word: str) -> None:
        curr = self
        for c in word:
            cNum = ord(c) - ord('a')
            if curr.children[cNum] is None:
                curr.children[cNum] = WordDictionary()

            curr = curr.children[cNum] 

        curr.endWith = True

    # def dive(self, word, pointer):
         

    def search(self, word: str) -> bool:
        
        def dive(word, curr):

            if len(word) == 0:
                return curr.endWith
            
            # if curr.endWith == True:
            #     return False

            ans = False

            if word[0] == '.':
                
                word = word[1:]

                for node in curr.children:
                    if node is not None:
                        ans = ans or dive(word, node)
            

            else:
                
                cNum = ord(word[0]) - ord('a')
                if curr.children[cNum] is None:
                    return False

                ans = ans or dive(word[1:], curr.children[cNum])
                    
                    #curr = curr.children[cNum]
                # ans = curr.endWith

            return ans 
        
        
        
        return dive(word, self)
            

        
        

        