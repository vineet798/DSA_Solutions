class Solution:
    def minCost(self, colors: str, neededTime: List[int]) -> int:
        sum = 0
        l = 0
        r = 1

        for i in range(len(colors)):
            if i > 0 and colors[i] == colors[i-1]:
                if neededTime[i-1] <= neededTime[i]:
                    sum += neededTime[i-1]
                else:
                    sum += neededTime[i]
                    #colors[i] = colors[i-1]
                    neededTime[i] = neededTime[i-1]
        
        return sum
        