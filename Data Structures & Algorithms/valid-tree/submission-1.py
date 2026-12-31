class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        self.s = set()
        self.d = {i: set() for i in range(n)}

        for edge in edges:
            self.d[edge[0]].add(edge[1])
            self.d[edge[1]].add(edge[0])


        def dfs(prev, curr):
            if curr in self.s:
                return False
            self.s.add(curr)
            out = True
            for i in self.d[curr]:
                if i != prev:
                    out &= dfs(curr, i)
            return out

        out = dfs(None, 0)

        for i in range(n):
            if i not in self.s:
                return False

        return out
