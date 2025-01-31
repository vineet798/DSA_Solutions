# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        unique = set()
        if head == None:
            return False
        else:
            slow = head
            p2 = head
            while slow != None and p2.next != None and slow.next != None and p2.next.next != None:
                slow = slow.next
                p2 = p2.next.next

                if slow == p2:
                    return True
                
            return False
            