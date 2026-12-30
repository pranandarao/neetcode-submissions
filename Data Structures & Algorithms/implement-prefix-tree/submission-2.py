class PrefixTree:

    def __init__(self):
        self.d = [dict(), False]

    def insert(self, word: str) -> None:
        t = self.d

        for c in word:
            if c not in t[0]:
                t[0][c] = [dict(), False]
            t = t[0][c]

        t[1] = True

    def search(self, word: str) -> bool:
        t = self.d

        for c in word:
            if c in t[0]:
                t = t[0][c]
            else:
                return False
        return t[1]

    def startsWith(self, prefix: str) -> bool:
        t = self.d

        for c in prefix:
            if c in t[0]:
                t = t[0][c]
            else:
                return False
        return True
        