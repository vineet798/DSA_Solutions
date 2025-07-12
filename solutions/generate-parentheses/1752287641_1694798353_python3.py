class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        res = []
        def dfs(stack,s,count):
            if len(s) == 2*n and not stack and count == n:
                res.append(s)
                return
            if len(s) > 2*n or count > n or (len(s)==2*n and stack):
                return
            
            stack.append('(')
            dfs(stack,s+'(',count+1)

            stack.pop()

            if stack:
                stack.pop()
                dfs(stack,s+')',count)
                stack.append('(')


           
         
        dfs([], '', 0)

        return res