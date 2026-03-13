class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        temp = []

        def subset_dfs(i):

            if i >= len(nums):
                res.append(temp.copy())
                return
            
            subset_dfs(i+1)
            temp.append(nums[i])
            subset_dfs(i+1)
            temp.pop()

        subset_dfs(0)
        return res


            
