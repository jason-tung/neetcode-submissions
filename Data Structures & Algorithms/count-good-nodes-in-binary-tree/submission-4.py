# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def sol(root, best):
            if not root:
                return 0
            next_best = max(root.val, best)
            modifier = 0
            if root.val >= best:
                modifier = 1
            return modifier + sol(root.left, next_best) + sol(root.right, next_best)
        return sol(root, -math.inf)