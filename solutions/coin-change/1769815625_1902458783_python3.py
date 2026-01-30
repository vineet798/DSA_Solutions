class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        memo = {}
        def coindfs(coins, amt):

            if amt == 0:
                return 0
            if amt < 0:
                return float('inf')
            if amt in memo:
                return memo[amt]
            t_min = float('inf')
            for c in coins:
                t_min = min(1 + coindfs(coins, amt-c), t_min)
            
            memo[amt] = t_min
            return memo[amt]
            

        if (coindfs(coins, amount)) == float("inf"):
            return -1
        else:
            return coindfs(coins, amount)