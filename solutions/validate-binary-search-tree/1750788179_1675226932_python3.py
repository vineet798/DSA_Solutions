# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:


        def valid(node, min1, max1):

            if not node:
                return True
            
            if not(node.val > min1 and node.val < max1):
                return False
            
            return valid(node.left, min1, node.val) and valid(node.right, node.val, max1)

        return valid(root, float("-inf"), float("inf"))
        