class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = {}

        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        
        sort_freq = []
        for bucket in freq:
            heapq.heappush(sort_freq, (freq[bucket], bucket))
            if len(sort_freq) > k:
                heapq.heappop(sort_freq)
            #print(sort_freq)
        

        res = []
        for i in range(k):
            res.append(sort_freq[0][1])
            heapq.heappop(sort_freq)
        return res




        