class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        for i in range(len(stones)):
            stones[i] = -stones[i]
        
        heapq.heapify(stones)

        while len(stones) >=2:
            t1, t2 = -heapq.heappop(stones), -heapq.heappop(stones)
            x = min(t1,t2)
            y = max(t1,t2)

            if x == y:
                continue
            y = y-x
            heapq.heappush(stones, -y)
        
        if len(stones) == 0:
            return 0
        else:
            return -stones[0]
            


        