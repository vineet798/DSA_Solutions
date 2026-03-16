class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        n = len(edges)
        dsu = [i for i in range(n+1)]
        rank = [1]*(n+1)

        def find(num: int):
            res = num

            while res != dsu[res]:
                dsu[res] = dsu[dsu[res]]
                res = dsu[res]
            
            return res

        def union(a:int, b:int):
            a_in, b_in = a, b
            a, b = find(a), find(b)

            if a == b:
                return [a_in,b_in]
            if rank[a] >= rank[b]:
                rank[a] += rank[b]
                dsu[b] = a
            if rank[b] > rank[a]:
                rank[b] += rank[a]
                dsu[a] = b
            return None
        
        res = 0
        for pa, pb in edges:
            cur = union(pa, pb)
            if cur:
                res = cur
        return res

        