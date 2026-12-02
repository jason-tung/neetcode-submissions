# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def count(root, greatest):
            if not root:
                return 0
            if root.val >= greatest:
                greatest = root.val
                add_val = 1
            else:
                add_val = 0
            return add_val + count(root.left, greatest) + count(root.right, greatest)
        return count(root, -math.inf)