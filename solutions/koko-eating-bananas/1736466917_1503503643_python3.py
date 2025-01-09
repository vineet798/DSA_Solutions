class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #piles = sorted(piles)
        options = []
       # for i in range(max(piles)+1):
            #options.append(i)
        #print(options)
        l = 1
        r = max(piles)
        k = float('inf')
        while l <= r:
            hours = 0
            m = (l+r)//2
            for each in piles:
                #print(each//options[m]+ (each%options[m] > 0))
                hours += each//m + (each%m > 0)
            #print("m",m,options[m],"hours:", hours)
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