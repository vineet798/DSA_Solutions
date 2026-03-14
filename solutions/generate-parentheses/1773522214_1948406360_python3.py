class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        res = []
        def backtrack(i, p, stack):
            
            if not stack and i == 2 * n:
                res.append(p)
                return
            if i > 2 * n:
                return
            
            stack.append('(')
            backtrack(i+1, p+'(', stack)
            stack.pop()

            if stack:
                stack.pop()
                backtrack(i+1, p +')',stack)
                stack.append('(')

        
        backtrack(0, "", [])
        return res