class Solution:
    def peakIndexInMountainArray(self, arr: List[int]) -> int:

        l = 0
        r = len(arr)-1
        while l <= r:
            m = (l+r)//2
            print(m)
            if m == 0:
                l = m + 1
                continue
            if m == len(arr)-1:
                r = m - 1
                continue
            if arr[m-1] < arr[m] < arr[m+1]:
                l = m+1
            elif arr[m-1] > arr[m] > arr[m+1]:
                r = m-1
            else:
                return m





        