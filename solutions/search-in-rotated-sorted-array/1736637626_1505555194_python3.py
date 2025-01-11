class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if not nums:
            return -1
        
        l, r = 0, len(nums) - 1

        # Step 1: Find the rotation point (smallest element's index)
        while l < r:
            m = (l + r) // 2
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        rotation_index = l

        # Step 2: Perform binary search with adjusted indices
        l, r = 0, len(nums) - 1
        while l <= r:
            m = (l + r) // 2
            real_m = (m + rotation_index) % len(nums)
            
            if nums[real_m] == target:
                return real_m
            elif nums[real_m] < target:
                l = m + 1
            else:
                r = m - 1

        return -1
