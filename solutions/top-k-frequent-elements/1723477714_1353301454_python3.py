class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        res = []

        sort = sorted(count.values(), reverse = True)
        sort = sort[:k]
        sort = set(sort)

        for each in count:
            if count[each] in sort:
                res.append(each)
    

        return res


        