# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def sol(node, largest):
            if not node:
                return 0
            incr_val = 0
            if node.val >= largest:
                incr_val = 1
                largest = node.val
            return incr_val + sol(node.left, largest) + sol(node.right, largest) 
        return sol(root, -math.inf)