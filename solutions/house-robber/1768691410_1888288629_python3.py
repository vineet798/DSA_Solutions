class Solution:
    def rob(self, nums: List[int]) -> int:

        def rob_helper(self, nums, i, memo):

            if i == 1:
                return max(nums[0], nums[1])
            if i == 0:
                return nums[0]
            if i in memo:
                return memo[i]

            memo[i] = max(nums[i]+rob_helper(self, nums, i-2, memo), rob_helper(self, nums , i-1, memo))

            return memo[i]



        return rob_helper(self, nums, len(nums)-1, {})   