class Solution:
    def romanToInt(self, s: str) -> int:
        Roman = {"I": 1,
                 "V": 5,
                 "X": 10,
                 "L": 50,
                 "C": 100,
                 "D": 500,
                 "M": 1000      
                          }
        res = 0
        s = s[::-1]
        for i in range(0,len(s)):
            if i > 0 and ((s[i] == "X" and s[i-1] == "L") or (s[i] == "X" and s[i-1] == "C") or  (s[i] == "C" and s[i-1] == "D") or (s[i] == "C" and s[i-1] == "M") or (s[i] == "I" and s[i-1] == "X") or (s[i] == "I" and s[i-1] == "V")):
                res -= Roman[s[i]]
                print('ye:',s[i],s[i-1])
            else:
                res += Roman[s[i]]


        return res
        