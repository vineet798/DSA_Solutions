class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        res = 0
        ops = "+-/*"
        for i in range(len(tokens)):
            stack.append(tokens[i])

            if stack[-1] == "/":
                stack.pop()
                operator1 = stack.pop()
                operator2 = stack.pop()
                #print(operator1,operator2)
                stack.append(int(int(operator2) / int(operator1)))
            
            if stack[-1] == "*":
                stack.pop()
                operator1 = stack.pop()
                operator2 = stack.pop()
                #print(operator1,operator2)
                stack.append(int(operator2) * int(operator1))
            
            if stack[-1] == "-":
                stack.pop()
                operator1 = stack.pop()
                operator2 = stack.pop()
                #print(operator1,operator2)
                stack.append(int(operator2) - int(operator1))
            
            if stack[-1] == "+":
                stack.pop()
                operator1 = stack.pop()
                operator2 = stack.pop()
                #print(operator1,operator2)
                stack.append(int(operator2) + int(operator1))

        return int(stack[-1])
