class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = len(numbers)-1
        r = 0

        while (numbers[l] + numbers[r] !=target and l > r):
            if numbers[l] + numbers[r] > target:
                l = l - 1

            if numbers[l] + numbers[r] < target:
                r = r + 1

            
        return [r+1,l+1]

        
        