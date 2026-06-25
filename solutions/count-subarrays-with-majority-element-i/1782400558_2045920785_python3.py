class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:

        res = 0
        s = 0
        for l in range(len(nums)):
            s = 0
            for r in range(l, len(nums)):

                if nums[r] == target:
                    s += 1
                
                if (r-l+1) // 2 < s:
                    res +=1 
        
        return res