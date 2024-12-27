class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        l,r = 0,0
        unique = set()
        while r < len(nums):
           #print('after',nums[l],nums[r],r-l, unique)
           #print('before',r,l,r-l, unique)
            if (r-l) <= k:
                if nums[r] in unique:
                    return True
                else:
                    unique.add(nums[r])
                    #print(unique)
                r = r + 1
            elif r-l > k:
                #print(nums[l])
                unique.remove(nums[l])
                #print(unique)
                l = l + 1
                #r = r + 1

            
        return False






        