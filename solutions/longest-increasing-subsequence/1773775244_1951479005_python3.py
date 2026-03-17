class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        memo = {}
        def dfs(i):

            if i in memo:
                return memo[i]
            c = 1
            for j in range(i+1, len(nums)):
                if nums[i] < nums[j]:
                    c = max(1+dfs(j), c)
            
            memo[i] = c
            return c
        
        res = 0
        for i in range(len(nums)):
            res = max(res, dfs(i))
        
        return res
                
            

            

        

        