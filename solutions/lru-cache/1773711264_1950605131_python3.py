class ListNode():

    def __init__(self, val :int = 0, key: int = 0):
        self.val = val
        self.key = key
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.map = {}
        self.head = ListNode()
        self.tail = ListNode()
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def remove(self, node: ListNode):
        nxt = node.next
        prev = node.prev
        prev.next = nxt
        nxt.prev = prev
    
    def insert(self, node:ListNode):
        cur_t = self.tail.prev
        cur_t.next = node
        node.prev = cur_t
        node.next = self.tail
        self.tail.prev = node

    def get(self, key: int) -> int:
        
        if key in self.map:
            self.remove(self.map[key])
            self.insert(self.map[key])
            return self.map[key].val
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        
        if key in self.map:
            self.remove(self.map[key])
            self.insert(self.map[key])
            self.map[key].val = value
        else:
            self.map[key] = ListNode(value, key)
            self.insert(self.map[key])

        if len(self.map) > self.capacity:
            n = self.head.next
            self.remove(n)
            del self.map[n.key]

       
        

        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)