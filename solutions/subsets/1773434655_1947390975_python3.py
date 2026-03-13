class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        self.res = []
        self.temp = []

        def subset_dfs(i):

            if i >= len(nums):
                self.res.append(self.temp.copy())
                return
            
            subset_dfs(i+1)
            self.temp.append(nums[i])
            subset_dfs(i+1)
            self.temp.pop()

        subset_dfs(0)
        return self.res


            
