class Solution:
    def letterCombinations(self, digits: str) -> List[str]:

        n = {'2':['a','b','c'],
             '3':['d','e','f'],
             '4':['g','h','i'],
             '5':['j','k','l'],
             '6':['m','n','o'],
             '7':['p','q','r','s'],
             '8':['t','u','v'],
             '9':['w','x','y','z']
            }
        res = []
        s = ''
        def dfs(i,s):
            if i > len(digits)-1 and s == '':
                return
            if i > len(digits)-1:
                res.append(s)
                return

            for j in range(len(n[digits[i]])):
                s += n[digits[i]][j]
                dfs(i+1,s)
                s = s[:-1]
        
        dfs(0,'')

        return res

        