"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:


        visited = {}
        def dfs(subroot):

            if not subroot:
                return None

            cur = Node(subroot.val, None)

            if subroot in visited:
                return visited[subroot]
            
            visited[subroot] = cur

            for node in subroot.neighbors:
                n = dfs(node)
                cur.neighbors.append(n)
            
            return cur
    
        return dfs(node)

        