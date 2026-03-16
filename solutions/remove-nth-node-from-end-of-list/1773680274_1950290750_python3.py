# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:


        count  = 0
        cur = head

        while cur:
            count +=1
            cur = cur.next
        
        if n == count:
            head = head.next
            return head

        cur = head
        cur_count = 1
        while cur:
            if count - cur_count == n:
                cur.next = cur.next.next
                break
            cur = cur.next
            cur_count += 1
        
        return head

        