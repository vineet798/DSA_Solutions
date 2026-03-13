class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:

        res = []
        chosen = []
        def combSumDfs(i, csum):

            if csum == target:
                res.append(chosen.copy())
                return
            if i >= len(candidates) or csum > target:
                return
            
            chosen.append(candidates[i])
            combSumDfs(i, csum+candidates[i])

            chosen.pop()
            combSumDfs(i+1, csum)

        combSumDfs(0, 0)
        return res