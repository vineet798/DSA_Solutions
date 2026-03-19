class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for a in asteroids:
            alive = True

            if a < 0:
                while alive and stack and stack[-1] > 0:
                    if abs(a) > stack[-1]:
                        stack.pop()
                    elif abs(a) < stack[-1]:
                        alive = False
                    else:
                        stack.pop()
                        alive = False

            if alive:
                stack.append(a)

        return stack