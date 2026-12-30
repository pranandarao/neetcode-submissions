"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        d = dict()

        t = head
        while t:
            d[t] = Node(t.val)
            t = t.next
        
        t = head
        while t:
            if t.next:
                d[t].next = d[t.next]
            t = t.next
        
        t = head
        while t:
            if t.random:
                d[t].random = d[t.random]
            t = t.next
        
        return d[head] if head else None


        