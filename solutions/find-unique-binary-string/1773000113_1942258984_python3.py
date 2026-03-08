class Solution:
    def findDifferentBinaryString(self, nums: List[str]) -> str:
        
        strings = set()

        for num in nums:
            strings.add(num)
        
        def binarydfs(n: int, s, strings):

            if len(s) == n:
                if s not in strings:
                    return s
                else:
                    return None
            

            zero_case = binarydfs(n, s+"0", strings)

            if zero_case:
                return zero_case
            else:
                one_case = binarydfs(n, s+"1", strings)
                if one_case:
                    return one_case
        
        return binarydfs(len(nums[0]),"",strings)


        