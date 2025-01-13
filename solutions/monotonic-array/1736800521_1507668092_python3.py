class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        dict = {}
        increasing = True
        decreasing = True
        for i in range(len(nums)-1):
            if nums[i] > nums[i+1]:
                #print(increasing)
                increasing = False
        for i in range(len(nums)-1):
            if nums[i] < nums[i+1]:
                decreasing = False
        
        return increasing or decreasing
        
            
        

        