class Solution:
    def isValid(self, s: str) -> bool:
        opens = "({["
        closed = ")}]"

        closed_map = {
            '}':'{',
            ')':'(',
            "]": "["
        }
        stack = []

        if len(s) <= 1:
            return False

        for each in s:
            if each in opens:
                stack.append(each)
            elif each in closed:
                if stack and closed_map[each] == stack[-1]:
                    stack.pop()
                else:
                    return False
            #print(stack)
        
        if len(stack) == 0:
            return True
        else:
            return False
            

        