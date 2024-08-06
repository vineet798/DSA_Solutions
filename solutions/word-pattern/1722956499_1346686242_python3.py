class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        dict = {}
        dict1 = {}
        s1 = s.split(" ")
        if len(pattern) != len(s1):
            return False

        for i in range(len(s1)):
            if pattern[i] in dict:
                if dict[pattern[i]] == s1[i]:
                    continue
                else:
                    return False
            if s1[i] in dict1:
                if dict1[s1[i]] == pattern[i]:
                    continue
                else:
                    return False
            else:
                dict[pattern[i]] = s1[i]
                dict1[s1[i]] = pattern[i]      
        return True
        