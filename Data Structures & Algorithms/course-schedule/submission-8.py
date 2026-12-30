class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        d = {i: set() for i in range(numCourses)}

        for i in prerequisites:
            d[i[0]].add(i[1])
        print(d)
        def dfs(n, s):
            nonlocal d

            if n in s:
                return False
            
            if not d[n]:
                return True

            s.add(n)
            for i in d[n]:
                if not dfs(i, s):
                    return False
            
            s.remove(n)
            d[n] = set()
            return True
        
        for i in d:
            if not dfs(i, set()):
                return False
        
        return True