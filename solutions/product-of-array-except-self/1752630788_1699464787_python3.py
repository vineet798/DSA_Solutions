class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        p = []
        p.append(nums[0])
        for i in range(1,len(nums)):
            p.append(p[-1]*nums[i])
        p1 = []
        p1.append(nums[-1])
        for i in range(len(nums)-2,-1,-1):
            p1.append(p1[-1]*nums[i])
        #print(p,p1)
        
        res = [1]*len(nums)
        for i in range(len(nums)):
            if i-1 < 0:
                res[i] = 1*p1[-(i+2)]
            elif i == len(nums)-1:
                res[i] = p[i-1]*1
            else:
                res[i] = p[i-1]*p1[-(i+2)]
        
        return res
            