class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        output = 0
        numap = {}

        if len(nums) < 1:
            return 0

        for each in nums:
            numap[each] = 0
        max1 = 0
        for each in numap:
            if each - 1 not in numap:
                numap[each] = each
                temp = each
                while temp + 1 in numap:
                    numap[temp + 1] = each 
                    temp = temp + 1
        
        #print(numap)
        for each in numap:
            if each - numap[each] > max1:
                max1 = each - numap[each]
            
        return max1 + 1
            
