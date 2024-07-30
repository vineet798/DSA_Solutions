class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        newmax = -1
        for i in range(len(arr)-1,-1,-1):
            maxnew = max(newmax, arr[i])
            arr[i] = newmax
            newmax = maxnew
           

        return arr
        