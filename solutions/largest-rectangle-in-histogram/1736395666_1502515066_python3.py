class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack_right = []
        right_b = len(heights)*[len(heights)]
        left_b  = len(heights)*[-1]
        stack_left = []

        for i in range(len(heights)):
            #print(stack_right)
            if not stack_right:
                stack_right.append(i)
            while stack_right and heights[i] < heights[stack_right[-1]]:
                right_b[stack_right.pop()] = i
            stack_right.append(i) 
        
        #print(stack_right,right_b)

        for i in range(len(heights)-1,-1,-1):
            #print(stack_left)
            while stack_left and heights[i] < heights[stack_left[-1]]:
                left_b[stack_left.pop()] = i
            stack_left.append(i) 
        
        #print(left_b,right_b)

        max_area = 0
        for i in range(len(right_b)):
                area = (-left_b[i] + right_b[i]-1)*(heights[i])
                if area > max_area:
                    max_area = area
        return max_area

        