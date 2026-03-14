class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        res = []
        p = []
        used = set()
        def dfs():
            if len(p) == len(nums):
                res.append(p.copy())
                return

            for j in range(len(nums)):
                if nums[j] in used:
                    continue
                p.append(nums[j])
                used.add(nums[j])
                dfs()
            
                used.remove(nums[j])
                p.pop()


        dfs()

        return res
        