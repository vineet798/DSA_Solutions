class Solution:
    def trap(self, height: List[int]) -> int:
        
        stack = []
        res = 0
        for i in range(len(height)):
            while stack and height[i] >= height[stack[-1]]:
                floor = stack.pop()

                if not stack:
                    break

                left = stack[-1]
                width = i - left - 1
                res += (min(height[left], height[i])-height[floor])*width
            stack.append(i)

        return res






