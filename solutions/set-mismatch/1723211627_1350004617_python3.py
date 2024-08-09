class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        res = []
        vals = {}
        missing = 0
        duplicate = 0

        for i in range(1,len(nums)+1):
            vals.setdefault(i,0)

        for i in range(len(nums)):
            vals[nums[i]] += 1
        
        for key in vals:
            if vals[key] == 0:
                missing = key
            if vals[key] == 2:
                duplicate = key

        res.append(duplicate)
        res.append(missing)
        return res
        