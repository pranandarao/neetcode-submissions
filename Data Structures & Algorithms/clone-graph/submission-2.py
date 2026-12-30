"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        if not node:
            return None

        self.d = dict()


        def dfs(n):
            if n in self.d:
                return
            self.d[n] = Node(n.val)
            for i in n.neighbors:
                dfs(i)
                self.d[n].neighbors.append(self.d[i])
        
        dfs(node)

        # for i in self.d.keys():
        #     for j in i.neighbors:
        #         self.d[i].neighbors.append(self.d[j])
        
        return self.d[node]
