class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        count = 0
        
        for i in range(len(tickets)):
            if i < k:
                count += min(tickets[k],tickets[i])
            elif i > k and tickets[i] >= tickets[k]:
                count += (min(tickets[k],tickets[i])-1)
            else:
                count += min(tickets[k],tickets[i])
        
        return count
        