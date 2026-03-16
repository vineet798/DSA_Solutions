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

        copies = {}

        if not head:
            return None

        cur = head
        count = 0
        while cur:
            copy = Node(cur.val)
            copies[cur] = copy
            cur = cur.next
        
        cur = head
        while cur != None:
            if cur.next == None:
                copies[cur].next = None
            else:
                copies[cur].next = copies[cur.next]
            if cur.random == None:
                copies[cur].random = None
            else:
                copies[cur].random = copies[cur.random]
            cur = cur.next
        
        return copies[head]

        