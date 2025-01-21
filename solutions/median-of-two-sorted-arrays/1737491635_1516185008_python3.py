class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        a = nums1
        b = nums2
        length = (len(a) + len(b))
        half = length // 2

        if len(a) > len(b):
            a,b = b,a
        l = 0
        r = len(a) - 1
        while True:
            i = (r + l)//2
            j = half - 1 - (i+1)

            left_partition_a = a[i] if i >=0 else float('-inf')
            right_partition_a = a[i+1] if i+1 < len(a) else float('inf')
            left_partition_b = b[j] if j >=0 else float('-inf')
            right_partition_b = b[j+1] if j+1 < len(b) else float('inf')

            if right_partition_a >= left_partition_b and right_partition_b >= left_partition_a:
                if (length)%2 == 1:
                    return min(right_partition_a, right_partition_b)  
                else:
                    return (min(right_partition_a, right_partition_b) + max(left_partition_a, left_partition_b))/2
            elif (left_partition_a > right_partition_b):
                r = i - 1
            else:
                l = i + 1

            
        