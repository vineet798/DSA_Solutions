class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return

        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        prev = None
        cur = slow.next
        slow.next = None

        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        
        pointer = head
        while prev:
            poi_nxt, prev_nxt = pointer.next, prev.next
            pointer.next = prev
            prev.next = poi_nxt
            pointer, prev = poi_nxt, prev_nxt
        
        return head