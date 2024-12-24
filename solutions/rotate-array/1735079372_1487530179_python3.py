class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        actk = k%len(nums)
        temp = nums[0:len(nums)-(actk)]
        print('temp', temp)
        nums[0:actk-1] = nums[len(nums)-(actk):len(nums)]
        #print('modify1',holder)
        nums[actk:len(nums)] = temp
        #print('modify2',nums)

        #print(nums)