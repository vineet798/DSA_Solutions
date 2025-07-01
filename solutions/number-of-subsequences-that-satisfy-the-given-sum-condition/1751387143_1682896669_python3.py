class Solution:
    def numSubseq(self, nums: List[int], target: int) -> int:

        nums = sorted(nums)
        l = 0
        r = len(nums)-1
        num = 0

        while l <= r:
            if nums[l] + nums[r] <= target:
                num += 2**(r-l)
                l += 1
            else:
                r -=1
        
        return num % (10**9+7)

        
            

        return num
        



        