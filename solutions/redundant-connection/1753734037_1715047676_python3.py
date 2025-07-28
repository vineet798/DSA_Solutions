class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        graph = defaultdict(list)

        for o,d in edges:
            graph[o].append(d)
            graph[d].append(o)

        visited = set()
        res = []
        cycle = -1
        def dfs(node,parent):
            nonlocal cycle
            if node in visited:
                cycle = node
                return True
            visited.add(node)
            for each in graph[node]:
                if each == parent:
                    continue
                if dfs(each, node):
                    if cycle != -1:
                         res.append([min(each,node),max(each,node)])
                    if node == cycle:
                        cycle = -1
                    return True
            
            return False
                
                
        dfs(1,-1)        
        for i in range(len(edges)-1,-1,-1):
            #print(edges[i],res)
            if edges[i] in res:
                return edges[i]


        
        