# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        num1 = ""
        num2 = ""
        cur = l1
        while cur:
            num1 += str(cur.val)
            cur = cur.next
        cur = l2
        while cur:
            num2 += str(cur.val)
            cur = cur.next
        
        num1, num2 = num1[::-1], num2[::-1]

        res = int(num1) + int(num2)
        res = str(res)
        res = res[::-1]

        prev = ListNode(int(res[0]))
        head = prev
        for i in range(1,len(res)):
            prev.next = ListNode(int(res[i]))
            prev = prev.next
        
        return head
        