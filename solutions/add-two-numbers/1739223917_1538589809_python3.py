# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr = l1
        curr1 = l2
        dummy = ListNode()
        res = dummy

        carry = 0
        s = 0
        count, count1 = 0 , 0
        while curr != None:
            count +=1
            curr = curr.next
        
        while curr1 != None:
            count1 +=1
            curr1 = curr1.next

        curr = l1
        curr1 = l2
        currcount = 0
        while curr != None or curr1 != None:
            currcount +=1
            if curr == None:
                s = curr1.val + carry
            elif curr1 == None:
                 s = curr.val + carry
            else:
                s = curr1.val + curr.val + carry

            if currcount == max(count, count1) and s >= 10:
                dummy.next = ListNode(s % 10)
                dummy.next.next = ListNode(1)
            else:
                if s > 9:
                    dummy.next = ListNode(s-10)
                    carry = 1
                else:
                    dummy.next = ListNode(s)
                    carry = 0
            
            dummy = dummy.next
            #print(dummy)

            if curr == None:
                curr1 = curr1.next
            elif curr1 == None:
                 curr = curr.next
            else:
                curr, curr1, = curr.next, curr1.next
        
        return res.next