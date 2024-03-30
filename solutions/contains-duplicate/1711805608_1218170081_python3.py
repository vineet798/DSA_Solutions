class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        dict = {}
        for each in nums:
            if each in dict.keys():
                return True
            dict[each] = 1
        return False

        