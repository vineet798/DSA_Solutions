class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        res = []
        chosen = []
        candidates = sorted(candidates)
        def dfs(i, csum):

            if csum == target:
                res.append(chosen.copy())
                return

            if i >= len(candidates) or csum > target:
                return
            
            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j-1]:
                    continue
                chosen.append(candidates[j])
                dfs(j+1, csum+candidates[j])
                chosen.pop()


        dfs(0,0)
        return res