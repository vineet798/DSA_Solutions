class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums)-1
        small = float('inf')
    
        while l <= r:
            if nums[l] < nums[r]:
                small = min(small,nums[l])
                break
            m = (l+r)//2
            small = min(small,nums[m])
            print(m,l,r)
            if nums[m] >= nums[l]:
                l = m + 1
            else:
                r = m - 1
            

        return small