class Solution(object):
    def decodeString(self, s):
        stack = []
        Num = 0
        String = ''
        for c in s:
            if c == '[':

                stack.append(String)
                stack.append(Num)
                String = ''
                Num = 0

            elif c == ']':
                num = stack.pop()
                prev = stack.pop()
                String = prev + num*String

            elif c.isdigit():
                Num = Num*10 + int(c)
            else:
                String += c
        return String