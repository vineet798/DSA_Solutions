# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        end = head
        lis = []
        if head == None:
            return None
        while end:
            lis.append(end)
            end = end.next
        
        l = 0
        r = len(lis)-1
        while l < r:
            #print(l,r)
            lis[l].next = lis[r]
            l = l + 1
            if l == r:
                break
            lis[r].next = lis[l]
            r = r-1

        lis[r].next = None
        return lis[0]

     
            

        