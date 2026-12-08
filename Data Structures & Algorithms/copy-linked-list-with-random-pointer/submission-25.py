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
        if not head:
            return None
        l1 = head
        while l1:
            l2 = Node(l1.val, next=l1.next)
            l1.next = l2
            l1 = l2.next
        l1 = head
        while l1:
            l2 = l1.next
            l2.random = l1.random.next if l1.random else None
            l1 = l2.next
        l1 = head
        res = l1.next
        while l1:
            l2 = l1.next
            nxt_l1 = l2.next
            l2.next = nxt_l1.next if nxt_l1 else None
            l1.next = l1 = nxt_l1
        return res
            
            
            