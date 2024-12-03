class Solution:
    def maxArea(self, height: List[int]) -> int:
        max1 = 0
        l = 0
        r = len(height)-1
        while (l < r):
            if min(height[l],height[r])*(r-l) >= max1:
                max1 = min(height[l],height[r])*(r-l)
            if height[l] <= height[r]:
                l = l + 1
            else:
                r = r - 1
            print(max1)
            
        return max1
        