class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        res = [0] + nums + [0]
        Lsum = 0
        Rsum = 0
        for i in range(1,len(nums)):
            Rsum += nums[i]
        
        if Lsum == Rsum:
            return 0
        
        for j in range(1,len(nums)):
            if Lsum-Rsum + nums[j]+nums[j-1] == 0:
                return j
            else:
                Lsum += nums[j-1]
                Rsum -= nums[j]
        
        return -1

        