class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        dict1 = set()
        res = []

        for i in range(1,len(nums)+1):
            dict1.add(i)
        for i in range(len(nums)):
            if nums[i] in dict1:
                dict1.remove(nums[i])
        for num in dict1:
            res.append(num)
        
        return res

            
        