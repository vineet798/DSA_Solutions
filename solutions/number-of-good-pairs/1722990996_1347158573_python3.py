class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        count = {}
        pairs = {}

        for i in range(len(nums)):
            if nums[i] in count:
                count[nums[i]] += 1
            else:
                count[nums[i]] = 1

        sum = 0
        for val in count.values():
            if val > 1:    
                sum += val*(val-1)//2
        
        return sum
            
        