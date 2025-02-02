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
        while curr:
            cnt = cnt + 1
            curr = curr.next
        if cnt == 0:
            return None
        if cnt == 1:
            curr = None
            return head.next
        curr = head
        if n == cnt:
            head = curr.next
            return head
        #if n == 1:
        
        while curr:
            count += 1
            print(cnt - count, curr.val)
            if cnt-count == n:
                curr.next = curr.next.next
            curr = curr.next
        
        return head
        