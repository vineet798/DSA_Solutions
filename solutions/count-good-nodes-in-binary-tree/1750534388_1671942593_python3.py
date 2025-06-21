# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        

        m = float("-inf")
        def dfs(root, m):

            if not root:
                return 0
            if root.val >= m:
                m = root.val
                count = 1
            else:
                count = 0

            left =  dfs(root.left,  m)
            right = dfs(root.right, m)
           

            return count + left + right
        
        return dfs(root, m)

