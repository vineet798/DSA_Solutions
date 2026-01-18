class Solution:
    def rob(self, nums: List[int]) -> int:
        
        prev2, prev1, cur = 0,0,0

        for num in nums[0:len(nums)-1]:

            cur = max(prev1, prev2+num)
            print(prev2, prev1, cur)
            prev2 = prev1
            prev1 = cur  
        
        temp = cur

        prev2, prev1, cur = 0,0,0

        for num in nums[1:len(nums)]:

            cur = max(prev1, prev2+num)
            print(prev2, prev1, cur)
            prev2 = prev1
            prev1 = cur

        if len(nums) == 1:
            return nums[0]
        return max(temp, cur)  

