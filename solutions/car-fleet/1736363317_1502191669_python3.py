class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = {}
        stack = []
        for i in range(len(position)):
            cars[position[i]] = speed[i]
        
        position = sorted(position)

        for i in range(len(position)):
            while stack and (target - position[i])/cars[position[i]] >= stack[-1]:
                stack.pop()
            stack.append((target - position[i])/cars[position[i]])
                
        return len(stack)

        

            
        