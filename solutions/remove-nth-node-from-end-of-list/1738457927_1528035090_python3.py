# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        curr = head
        count = 0
        cnt = 0
        dummy = ListNode()
        dummy.next = head
        curr = dummy
        while curr:
            cnt = cnt + 1
            curr = curr.next
        
        curr = dummy
        while curr:
            count += 1
            #print(cnt - count, curr.val)
            if cnt-count == n:
                curr.next = curr.next.next
            curr = curr.next
        
        return dummy.next
        