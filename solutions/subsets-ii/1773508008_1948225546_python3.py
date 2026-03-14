class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        res = []
        subset = []
        nums = sorted(nums)
        def dfs(i):
            if i > len(nums):
                return
            if i == len(nums):
                res.append(subset.copy())
                return

            subset.append(nums[i])
            dfs(i+1)
            subset.pop()
            
            nxt = i+1
            while nxt < len(nums) and nums[i] == nums[nxt]:
                nxt += 1
            
            dfs(nxt)

        dfs(0)
        return res
        