class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 1
        res = 0
        char_freq = defaultdict(int)
        if len(s) == 0:
            return 0
        char_freq[s[l]] += 1
        if len(s) == 1:
            return 1
        while l <= r and r < len(s):
            
            #print(char_freq)
            if char_freq[s[r]] < 1:
                char_freq[s[r]] += 1
                r = r + 1
                res = max((r-l),res)
            else:
                char_freq[s[l]] -= 1
                l = l + 1
        
        return res

