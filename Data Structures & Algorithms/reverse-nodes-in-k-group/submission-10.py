# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        res = prev_group = ListNode()
        while head:
            kth = first = head
            for _ in range(k - 1):
                kth = kth.next 
                if not kth:
                    return res.next 
            prev = kth.next
            for _ in range(k):
                nxt, head.next = head.next, prev
                prev, head = head, nxt
            prev_group.next = kth
            prev_group = first
        return res.next
        