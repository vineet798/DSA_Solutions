class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        u = set()
        u1 = set()
        res = []

        for i in range(len(nums1)):
            u.add(nums1[i])
        for j in range(len(nums2)):
            u1.add(nums2[j])
        for val in u:
            if val in u1:
                res.append(val)

        return res

        