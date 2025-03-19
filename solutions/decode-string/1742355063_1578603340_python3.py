class Solution(object):
    def decodeString(self, s):
        stack = []
        Num = 0
        String = ''
        num = ''
        for char in s:
            if char != "]":
                stack.append(char)
            
            if char == "]":
                String = ''
                while stack[-1] != '[':
                    String = stack.pop() + String
                stack.pop()
                num = ''
                while stack and stack[-1].isdigit():
                    num = stack.pop() + num

                stack.append(String * int(num))
                

        res = ''
        for each in stack:
            res += each
        
        return res