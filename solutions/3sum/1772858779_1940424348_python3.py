class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        nums = sorted(nums)
        res = []
        for i in range(len(nums)):
            #print(nums)
            if i > 0 and nums[i] == nums[i-1]:
                #print(nums, i)
                continue

            l = i+1
            r = len(nums)-1

            while l < r:
                if l > i+1 and nums[l] == nums[l-1]:
                    l+=1
                    continue
                if nums[l] + nums[r] < -nums[i]:
                    l +=1
                elif nums[l] + nums[r] > -nums[i]:
                    r -=1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l+=1
                    r-=1

        return res            

        