# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':

        def dfs(root, node1, node2):
            if root == None:
                return None
            if root == node1 or root == node2:
                return root
                
            right = dfs(root.right, node1, node2)
            left = dfs(root.left, node1, node2)

            if right and left:
                return root
            
            elif left != None:
                return left
            elif right != None:
                return right
            
                
        
        return dfs(root, p, q)
            