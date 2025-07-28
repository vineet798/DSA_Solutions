class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        
        def has_cycle(u, v):
            # Check if there's already a path from u to v
            visited = set()
            
            def dfs(node, target):
                if node == target:
                    return True
                visited.add(node)
                for neighbor in graph[node]:
                    if neighbor not in visited:
                        if dfs(neighbor, target):
                            return True
                return False
            
            return dfs(u, v)
        
        # Add edges one by one
        for u, v in edges:
            # Check if adding this edge creates a cycle
            if u in graph and v in graph and has_cycle(u, v):
                return [u, v]
            
            # Add the edge
            graph[u].append(v)
            graph[v].append(u)
        
        return []

        
        