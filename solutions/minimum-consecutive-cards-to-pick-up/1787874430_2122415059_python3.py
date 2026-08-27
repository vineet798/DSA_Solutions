class Solution:
    def minimumCardPickup(self, cards: List[int]) -> int:

        l = 0
        pairs = {}
        res = 0
        for r in range(len(cards)):

            if cards[r] in pairs:
                new_bound = pairs[cards[r]]
                while l < new_bound:
                    if cards[l] in pairs and pairs[cards[l]] <= new_bound:
                        del(pairs[cards[l]])
                    l +=1
                pairs[cards[r]] = r

                if res > 0:
                    res = min(res, r-l+1)
                else:
                    res = r-l+1
            else:
                pairs[cards[r]] = r

        if res == 0:
            return -1
        else:
            return res


        