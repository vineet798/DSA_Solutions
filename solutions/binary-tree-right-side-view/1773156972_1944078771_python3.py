# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        

        queue = deque()
        res = []
        if root:
            queue.append(root)
        else:
            return []
        while queue:

            res.append(queue[-1].val)

            for i in range(len(queue)):
                
                q = queue.popleft()

                if q.left:
                    queue.append(q.left)
                if q.right:
                    queue.append(q.right)


        return res                