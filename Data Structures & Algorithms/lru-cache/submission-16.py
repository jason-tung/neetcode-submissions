class Node:
    def __init__(self, key, val):
        self.next = self.prev = None
        self.key, self.val = key, val

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.d = {}
        self.l, self.r = Node(0,0), Node(0,0)
        self.l.next, self.r.prev = self.r, self.l

    def ins(self, node):
        fst, snd = self.l, self.l.next
        fst.next = snd.prev = node
        node.prev, node.next = fst, snd

    def rm(self, node):
        bk, fwd = node.prev, node.next
        bk.next, fwd.prev = fwd, bk

    def get(self, key: int) -> int:
        if key not in self.d:
            return -1
        self.rm(self.d[key])
        self.ins(self.d[key])
        return self.d[key].val

    def put(self, key: int, value: int) -> None:
        if key not in self.d:
            self.d[key] = Node(key, value)
        else:
            self.d[key].val = value
            self.rm(self.d[key])
        self.ins(self.d[key])
        if len(self.d) > self.cap:
            rm_node = self.r.prev
            self.rm(rm_node)
            del self.d[rm_node.key]

        
        
