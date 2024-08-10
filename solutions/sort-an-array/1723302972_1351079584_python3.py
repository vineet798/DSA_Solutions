class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        length = len(nums)
        temp = 0
        temp2 = 0
        count = Counter(nums)
        min1 = min(nums)
        max1 = max(nums)
        res = []
        for i in range(min1, max1+1):
            if i in count:
                for j in range(count[i]):
                    res.append(i)
     
        return res
        