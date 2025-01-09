class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        k = float('inf')
        while l <= r:
            hours = 0
            m = (l+r)//2
            
            for each in piles:
                hours += each//m + (each%m > 0)

            if hours > h:
                l = m + 1

            elif hours <= h:
                if m < k:
                    k = m
                r = m - 1 

        return k

                


        '''print(trying)
        for i in range(len(piles)):
            piles[i] = piles[i]/(h//len(piles))
        print(piles) '''