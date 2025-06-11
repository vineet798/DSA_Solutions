# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        if root == None:
            return True

        def dfs(node):

            if node == None:
                return [True, 1]

            left = dfs(node.left)[1]
            right = dfs(node.right)[1]
            b = (left - right)*(left-right) <= 1 and dfs(node.right)[0] and dfs(node.left)[0]
            return [b,max(left, right)+1]

        return dfs(root)[0]