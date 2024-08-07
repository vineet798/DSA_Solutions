class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        numc = sorted(nums)
        return -(numc[0]*numc[1]) + (numc[-1]*numc[-2])