class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        res = []
        s = []
        nums = sorted(nums)

        def dfs(i):

            if i > len(nums)-1:
                res.append(s.copy()) #why do we use copy() in recursion problems?
                return

            s.append(nums[i])
            dfs(i+1)

            s.pop()

            while i+1 < len(nums) and nums[i] == nums[i+1]:
                i = i + 1
            
            dfs(i+1)
        
        dfs(0)

        return res

        