class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        piles = sorted(piles)
        l, r = 1, max(piles)
        res = 0

        while l <= r:
            count = 0
            m = (l+r)//2
            for i in range(len(piles)):
                count += ceil(piles[i]/m)
            
            if count > h:
                l = m + 1
            elif count <= h:
                res = m
                r = m - 1

        return res
           

