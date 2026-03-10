# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        self.count = 0
        def good_dfs(root, cur_max):
            if not root:
                return
            if root.val >= cur_max:
                self.count +=1

            good_dfs(root.left, max(root.val, cur_max))
            good_dfs(root.right, max(root.val, cur_max))


        good_dfs(root, float("-inf"))   
        return self.count     