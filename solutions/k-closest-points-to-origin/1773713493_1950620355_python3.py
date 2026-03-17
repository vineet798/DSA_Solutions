class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        heap = []

        for i in range(len(points)):
            x,y = points[i][0], points[i][1]
            distance = x*x + y*y
            heapq.heappush(heap, (-distance, [x,y]))

            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []
        for d, point in heap:
            res.append(point)
        
        return res

        