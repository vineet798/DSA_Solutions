# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.max_len = 0

        def maxdepth(node):
            if node == None:
                return 0

            left = maxdepth(node.left)
            right = maxdepth(node.right)

            self.max_len = max(self.max_len,left+right)

            return 1 + max(left,right)
        
        maxdepth(root)

        return self.max_len
        
        
    
        