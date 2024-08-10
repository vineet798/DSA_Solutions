class Solution:
    def specialArray(self, nums: List[int]) -> int:
        sort = sorted(nums)
        length = len(sort)
        res = -1
        count = 0
        for i in range(len(sort)-1):
            print(sort[i],length)
            if i > 0:
                if sort[i] >= length and length > sort[i-1]:
                    return length
            elif sort[i] >= length:
                return length
            if sort[i] != sort[i+1]:
                length -=1
                length -= count
                count = 0
            else:
                count +=1
        
        if len(sort) == 1:
            if sort[0] >= length:
                return length
        
        return res

