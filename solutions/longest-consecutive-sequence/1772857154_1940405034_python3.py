class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        seq = {}
        for i in range(len(nums)):
            seq[nums[i]] = 0
        
        res = 0
        for key in seq:
            t = key
            c = 1
            if key-1 not in seq:
                while t+1 in seq:
                    print(t,c)
                    c = c + 1
                    t = t+1
            
            res = max(res, c)
                
        return res