class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        s = 10**4
        s1 = 10**4
        m = 0
        m1 = 0

        numc = {}
        for i in range(len(nums)):
            numc.setdefault(nums[i],0)
            numc[nums[i]] += 1
        
        m = max(numc)
        numc[m] -= 1
        if numc[m] == 0:
            del(numc[m])
        m1 = max(numc)
        if numc[m1] == 0:
            del(numc[m1])
        s = min(numc)
        numc[s] -= 1
        if numc[s] == 0:
            del(numc[s])
        s1 = min(numc)
        if numc[s1] == 0:
            del(numc[s1])
        
            


        
        return (m*m1)-(s*s1)