class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        outputlist = []
        compliments = {}
        for i in range(len(nums)):
            if target - nums[i] not in compliments:
                compliments[target - nums[i]] = i
            if (nums[i] in compliments.keys() and i != compliments[nums[i]]):
                return [compliments[nums[i]],i]
           
        