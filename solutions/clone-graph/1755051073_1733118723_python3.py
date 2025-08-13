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

        clones: Dict[Node, Node] = {}

        def dfs(u: 'Node') -> 'Node':
            if u in clones:
                return clones[u]
            copy = Node(u.val)          # create clone immediately
            clones[u] = copy            # memoize before exploring neighbors (handles cycles)
            for v in u.neighbors:
                copy.neighbors.append(dfs(v))  # append cloned neighbor
            return copy

        return dfs(node)
