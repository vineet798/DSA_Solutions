class Solution:
    def minimumCost(self, nums: List[int]) -> int:
        n, n1, n2 =float("inf"), float("inf"), float("inf")
        n2 = nums[0]
        nums.remove(n2)
        n1 = min(nums)
        nums.remove(n1)
        n = min(nums)
        
        print(n, n1, n2)
        return n + n1 + n2

