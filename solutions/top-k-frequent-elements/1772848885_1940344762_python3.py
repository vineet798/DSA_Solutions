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
            sort_freq.append((freq[bucket], bucket))
        
        sort_freq = sorted(sort_freq, reverse=True)

        res = []
        for i in range(k):
            res.append(sort_freq[i][1])

        return res



        