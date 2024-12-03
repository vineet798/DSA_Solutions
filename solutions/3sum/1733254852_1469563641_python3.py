class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        output = []
        sortnums = sorted(nums)
        curr = 0

        while (curr < len(sortnums)-1):
            if (curr > 0 and sortnums[curr]==sortnums[curr-1]):
                curr = curr + 1
                continue
            l = curr + 1
            r = len(sortnums)-1
            target = -sortnums[curr]
            while (l < r):
                if l > curr + 1 and sortnums[l] == sortnums[l-1]:
                    l = l + 1
                    continue
                if r < len(sortnums)-1 and sortnums[r] == sortnums[r+1]:
                    r = r - 1
                    continue
                if sortnums[l] + sortnums[r] == target:
                    output.append([sortnums[curr],sortnums[l],sortnums[r]])
                    l = l + 1
                    r = r - 1
                    
                elif sortnums[l] + sortnums[r] > target:
                    r = r - 1
                else:
                    l = l + 1

            curr +=1

        return output
