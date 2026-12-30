class WordDictionary:

    def __init__(self):
        self.d = [dict(), False]

    def addWord(self, word: str) -> None:
        t = self.d

        for c in word:
            if c not in t[0]:
                t[0][c] = [dict(), False]
            t = t[0][c]
        
        t[1] = True

    def search(self, word: str) -> bool:

        def dfs(word, d):
            
            if word == "":
                return False
            if len(word) == 1:
                if word == '.':
                    for c in d[0]:
                        if d[0][c][1]:
                            return True
                    return False
                if word in d[0]:
                    return d[0][word][1]
                return False
            
            out = False
            if word[0] != '.':
                if word[0] in d[0]:
                    return dfs(word[1:], d[0][word[0]])
            else:
                for c in d[0]:
                    out |= dfs(word[1:], d[0][c])
            return out
        
        t = self.d

        return dfs(word, t)
        
