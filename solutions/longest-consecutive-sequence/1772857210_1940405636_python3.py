class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        seq = set()
        for i in range(len(nums)):
            seq.add(nums[i])
        
        res = 0
        for key in seq:
            t = key
            c = 1
            if key-1 not in seq:
                while t+1 in seq:
                    c = c + 1
                    t = t+1
            
            res = max(res, c)
                
        return res