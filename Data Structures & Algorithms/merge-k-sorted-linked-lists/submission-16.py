# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

def getincr():
    i = 0
    def incr():
        nonlocal i
        i += 1
        return i
    return incr

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        incr = getincr()
        dummy = res = ListNode()
        pq = [(lists[i].val, incr(), lists[i]) for i in range(len(lists)) if lists[i]]
        heapq.heapify(pq)
        i = len(lists)
        while pq:
            _, _, node = heapq.heappop(pq)
            res.next = res = node
            nxt = node.next
            if nxt:
                heapq.heappush(pq, (nxt.val, incr(), nxt))
        return dummy.next