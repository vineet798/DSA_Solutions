class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums)-1
        small = nums[0]
        if len(nums) < 3:
            return min(nums)
        while l <= r:
            m = (l+r)//2

            print(m,l,r)

            if nums[m] > small:
                l = m + 1
            elif nums[m] <= small:
                small = nums[m]
                r = m - 1
            

        return small