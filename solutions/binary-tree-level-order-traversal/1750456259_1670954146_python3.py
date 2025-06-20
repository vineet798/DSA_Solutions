# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        if not root:
            return []
        res = []
        queue = [root]
        while queue != []:
            op = []
            for each in queue:
                op.append(each.val)
            res.append(op)
            
            for i in range(len(queue)):
                temp = queue.pop(0)
                if temp and temp.left:
                    queue.append(temp.left)
                if temp and temp.right:
                    queue.append(temp.right)
            
        return res
            
                
            

        