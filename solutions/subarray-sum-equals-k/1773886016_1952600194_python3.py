class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = {0:1}
        s = 0
        res = 0
        for i in range(len(nums)):
        
            s += nums[i]
            d = s - k
            res += prefix.get(d, 0)
            prefix[s] = 1 + prefix.get(s, 0)
    
        return res

    
        