class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        c =  Counter(tasks)

        freqs = []
        for count in c.values():
            freqs.append(count*-1)

        heapq.heapify(freqs)
        queue = deque()

        time = 0
        while queue or freqs:

            time +=1

            while queue and time == queue[0][0]:
                heapq.heappush(freqs,queue[0][1])
                queue.popleft()
            
            if freqs:
                t = heapq.heappop(freqs)
                if t+1 < 0:
                    queue.append((time+n+1, t+1))

        return time
