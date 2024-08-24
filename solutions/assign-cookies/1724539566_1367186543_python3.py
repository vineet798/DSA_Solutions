class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        i = 0
        j = 0
        count  = 0

        g = sorted(g)
        s =  sorted(s)

        while j < len(s) and i < len(g):
            if g[i] <= s[j]:
                count +=1
                j += 1
                i += 1
            elif g[i] > s[j]:
                j +=1
        return count



        