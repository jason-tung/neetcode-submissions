class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.l = ListNode(0, 0)
        self.r = ListNode(0, 0)
        self.l.next = self.r
        self.r.prev = self.l
        self.d = {}

    def remove(self, node):
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev
    
    def ins(self, node):
        prev, next = self.l, self.l.next
        node.prev, node.next = prev, next
        prev.next = next.prev = node

    def get(self, key: int) -> int:
        if key in self.d:
            n = self.d[key]
            self.remove(n)
            self.ins(n)
            return n.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.d:
            n = self.d[key]
            n.val = value
            self.remove(n)
        else:
            n = ListNode(key, value)
            self.d[key] = n
        self.ins(n)
        if len(self.d) > self.capacity:
            rem = self.r.prev
            self.remove(rem)
            del self.d[rem.key]
