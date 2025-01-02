class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        from collections import deque
        queue = deque()
        res = []

        l = 0
        for r in range(len(nums)):
            #r - (k-1) = boundary of window
            while (queue and queue[0] < r - (k-1)):
                queue.popleft()
            
            while queue and (nums[r] > nums[queue[-1]]):
                #print('removed')
                #print(r - (k-1))
                queue.pop()
            queue.append(r)
            
            if r - (k-1) >= 0 and len(queue) > 0:
                res.append(nums[queue[0]])
                
                

            
            #print(queue)
            
            #print(l,r,res)

        return res
