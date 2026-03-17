class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        freq = {}
        for task in tasks:
            if task in freq:
                freq[task] += 1
            else:
                freq[task] = 1
        
        heap = []
        for task in freq:
            heapq.heappush(heap, -freq[task])
        
        queue = deque()
        t = 0
        while queue or heap:

            t = t + 1

            while queue and t == queue[0][1]:
                heapq.heappush(heap, queue[0][0])
                queue.popleft()
            
            if heap:
                cur_task = heapq.heappop(heap)
                if (cur_task+1 < 0):
                    cur_task +=1
                    queue.append((cur_task, t+n+1))
        
        return t



        