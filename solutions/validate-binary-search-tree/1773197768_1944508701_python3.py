# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def valid_dfs(subroot, min_bound, max_bound):

            if not subroot:
                return True
            if not(subroot.val < max_bound and subroot.val > min_bound):
                return False

            return valid_dfs(subroot.left, min_bound, subroot.val) and valid_dfs(subroot.right, subroot.val, max_bound)
        

        return valid_dfs(root, float("-inf"), float("inf"))
