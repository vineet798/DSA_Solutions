# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

from typing import Optional, Dict

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        clone = {}
        def dfs(n):
            if n in clone:
                return clone[n]
            else:
                clone[n] = Node(n.val)
            
            for neigh in n.neighbors:
                clone[n].neighbors.append(dfs(neigh))
            
            return clone[n]
        
        return dfs(node)

