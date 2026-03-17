class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        cur_max = 1
        cur_min = 1
        res = max(nums)

        for n in nums:
            tmp = n*cur_max
            cur_max = max(n*cur_max, n*cur_min, n)
            cur_min = min(tmp, n*cur_min, n)
            res = max(res, cur_max)
        
        return res