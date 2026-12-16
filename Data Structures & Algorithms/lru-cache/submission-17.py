class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val 
        self.next = self.prev = None

    def __str__(self):
        return f'@Node key:{self.key},val:{self.val}'

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.nodes = {}
        self.l, self.r = Node(0, 0), Node(0,0)
        self.l.next, self.r.prev = self.r, self.l

    def remove(self, node):
        p,n = node.prev, node.next
        p.next, n.prev = n, p

    def ins(self, node):
        first = self.l.next
        self.l.next = first.prev = node
        node.next, node.prev = first, self.l

    def get(self, key: int) -> int:
        if key not in self.nodes:
            return -1
        node = self.nodes[key]
        self.remove(node)
        self.ins(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key not in self.nodes:
            self.nodes[key] = Node(key, value)
        else:
            self.remove(self.nodes[key])
            self.nodes[key].val = value
        node = self.nodes[key]
        self.ins(node)
        if len(self.nodes) > self.cap:
            last = self.r.prev
            del self.nodes[last.key]
            self.remove(last)
        



