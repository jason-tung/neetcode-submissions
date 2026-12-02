# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        prev_group = dummy = ListNode(next=head)
        while head:
            first = kth = head
            for _ in range(k - 1):
                kth = kth.next
                if not kth:
                    return dummy.next
            prev_group.next = kth
            prev_group = first
            prev = head = kth.next
            for _ in range(k):
                first.next, first, prev = prev, first.next, first
        return dummy.next

            