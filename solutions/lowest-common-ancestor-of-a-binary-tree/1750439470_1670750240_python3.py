# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        a = []

        def dfs(node1, node2, path):
            if node1 == None:
                return False
            path.append(node1)
            if node1 == node2:
                return True
            if dfs(node1.right, node2,path) or dfs(node1.left, node2,path):
                return True

            path.pop()
            return False
        

        path1 = []
        path2 = []
        dfs(root, p, path1)
        dfs(root, q, path2)
        
        com = None
        for i in range(min(len(path1),len(path2))):
            if path1[i] == path2[i]:
                com = path1[i]
        
        return com
            