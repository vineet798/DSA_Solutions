class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = len(temperatures)*[0]
        for i in range(len(temperatures)):
            if stack and temperatures[i] <= temperatures[stack[-1]]:
                stack.append(i)
                #print('less', stack)
                continue
            else:
                while stack and temperatures[i] > temperatures[stack[-1]]:
                    #print('more',i - stack[-1], stack)
                    res[stack[-1]] = i - stack[-1]
                    stack.pop()
                stack.append(i) 

                #print('yes')
            
        return res




            
        