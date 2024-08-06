class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        dict = {}
        for i in range(len(nums)-1):
            if nums[i] > nums[i+1]:
                dict[i] = 0
            if nums[i] < nums[i+1]:
                dict[i] = 1
        if len(dict) > 0:
            return min(dict.values()) == max(dict.values())
        else: return True
        

        