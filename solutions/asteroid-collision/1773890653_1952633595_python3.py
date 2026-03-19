class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:

        stack = []

        for i in range(len(asteroids)):
            a = asteroids[i]
            combined = False
            double = False

            if a < 0:
                while stack and stack[-1] > 0:
                    
                    if abs(a) > stack[-1]:
                        stack.pop()
                    elif abs(a) < stack[-1]:
                        combined = True
                        break
                    else:
                        stack.pop()
                        double = True
                        break
                
            if not combined and not double:
                stack.append(a)

            
        return stack
            