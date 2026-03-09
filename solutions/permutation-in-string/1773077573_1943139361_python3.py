class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        char_freq = defaultdict(int)
        l = 0
        for letter in s1:
            char_freq[letter] += 1
        char_freq_check = {}

        k = len(s1)
        window = defaultdict(int)
        for r in range(len(s2)):
            window[s2[r]] += 1

            if r - k >= 0:
                window[s2[r-k]] -=1
                if window[s2[r-k]] == 0:
                    del window[s2[r-k]]

            if window == char_freq:
                return True
        
        return False
                
            
            
            
                
