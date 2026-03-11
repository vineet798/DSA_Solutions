# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        self.res = root.val

        def max_path_dfs(self, subroot: TreeNode) -> int:

            if not subroot:
                return 0

            right = max(max_path_dfs(self,subroot.right),0)
            left = max(max_path_dfs(self,subroot.left), 0)
            self.res = max(self.res, left+right+subroot.val)

            return subroot.val + max(left, right)
        
        
        max_path_dfs(self,root)
        return self.res