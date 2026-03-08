class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        stack = []
        position_speed = []

        for i in range(len(position)):
            position_speed.append((position[i], speed[i]))
        
        position_speed = sorted(position_speed)

        for i in range(len(position)):
            while (stack and (target - position_speed[i][0]) / position_speed[i][1] >= stack[-1]):
                cur = stack.pop()
        
            stack.append((target - position_speed[i][0]) / position_speed[i][1])
        
        return len(stack)
