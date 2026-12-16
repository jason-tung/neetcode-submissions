# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        m = -math.inf
        def helper(root):
            if not root:
                return 0
            l,r = max(helper(root.left), 0), max(helper(root.right), 0)
            nonlocal m
            m = max(m, l + r + root.val)
            return max(l + root.val, r + root.val)
        helper(root)
        return m