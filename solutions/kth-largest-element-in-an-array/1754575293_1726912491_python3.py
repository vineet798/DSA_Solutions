class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        res = []
        heapq.heapify(res)

        for i in range(len(nums)):
            heapq.heappush(res,nums[i])
            #print(res)

            if len(res) > k:
                #print('uwu')
                heapq.heappop(res)
        

        return res[0]

   

        
        