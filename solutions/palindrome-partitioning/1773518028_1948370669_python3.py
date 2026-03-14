class Solution:
    def partition(self, s: str) -> List[List[str]]:

        res = []
        pal_list = []
        p = ""
        def dfs(i: int, sub: str):

            if i > len(s)-1:
                res.append(pal_list.copy())
                return
            
            for j in range(i, len(s)):

                if s[i:j+1] == s[i:j+1][::-1]:
                    
                    pal_list.append(s[i:j+1])
                    dfs(j+1, p)
                    pal_list.pop()


        dfs(0, "")
        return res

