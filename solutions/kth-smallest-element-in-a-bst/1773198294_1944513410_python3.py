# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        self.res = []
        
        def k_dfs(subroot, k):

            if not subroot:
                return 
            k_dfs(subroot.left,k)
            self.res.append(subroot.val)
            k_dfs(subroot.right,k)

        k_dfs(root, k)
        return self.res[k-1]