# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        
        self.res = 0
        def lca(subroot, p, q):

            if not subroot or not p or not q:
                return None

            if max(p.val, q.val) < subroot.val:
                return lca(subroot.left, p, q)
            elif min(p.val, q.val) > subroot.val:
                return lca(subroot.right, p, q)
            else:
                return subroot

        return lca(root, p, q)


            
