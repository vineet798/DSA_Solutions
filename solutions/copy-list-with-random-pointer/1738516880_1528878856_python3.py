"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dummy = ListNode()
        tail = dummy

        curr = head
        idx = []
        copy = {}
        while curr:
            idx.append(tail)
            tail.next = ListNode(curr.val)
            copy[curr] = tail.next
            curr = curr.next
            tail = tail.next
        

        #print(copy)
        curr = head
        tail = dummy.next
        while curr:
            if curr.random == None:
                tail.random = None
            else:
                #print(curr.random.val)
                tail.random = copy[curr.random]
                #print(tail.random)
                
            curr = curr.next
            tail = tail.next
        
            
        return dummy.next