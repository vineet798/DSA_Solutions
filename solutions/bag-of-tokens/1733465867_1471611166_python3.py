class Solution:
    def bagOfTokensScore(self, tokens: List[int], power: int) -> int:
        sort = sorted(tokens)
        l = 0
        r = len(tokens)
        count = 0
        temp = 0
        if len(sort)>0 and r == l:
            if sort[l] <= power:
                return 1
            else:
                return 0
        if r == -1:
            return 0
        while (l < r):
            if l == 0 and sort[l] > power:
                return 0
            if sort[l] <= power:
                power = power - sort[l]
                count = count + 1
                l = l + 1
                #print("happens")
            else:
                temp +=1
                if temp ==2:
                    temp = 0
                    r = r-1
                else:
                    power = power + sort[r-1]
                    count = count - 1

                #print("second happens")
            #print(l,r,power,count)
        return count
                



            
        