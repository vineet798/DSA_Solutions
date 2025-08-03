class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        

        seen = []
        res = []
        def dfs(i,sum):
            if i >= len(candidates) or sum > target:
                return
            if sum == target:
                res.append(seen.copy())
                return 
                
            seen.append(candidates[i])
            sum += candidates[i]
            dfs(i, sum)
            seen.pop()
            sum -=candidates[i]
            dfs(i+1, sum)

        dfs(0,0)
        return res
            

