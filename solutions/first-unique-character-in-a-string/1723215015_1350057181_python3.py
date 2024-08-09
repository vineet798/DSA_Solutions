class Solution:
    def firstUniqChar(self, s: str) -> int:
        count = Counter(s)
        res = -1
        index = {}

        for i in range(len(s)):
            index[s[i]] = i


        for c in count:
            if count[c] == 1:
                return index[c]
        
        return res

        