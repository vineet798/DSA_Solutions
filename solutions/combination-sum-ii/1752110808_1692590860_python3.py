class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        res = []
        p = []
        seen = set()
        sort = sorted(candidates)
        def dfs(i, total):

            if total == target:
                res.append(p.copy())
                return

            if i > len(candidates)-1 or total > target:
                return

            

            p.append(sort[i])
            dfs(i+1,total+sort[i])

            p.pop()
            next_i = i+1
            while next_i < len(sort) and sort[i] == sort[next_i]:
                next_i += 1
            dfs(next_i,total)
        

        dfs(0,0)

        return res



            
        