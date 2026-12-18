# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = defaultdict(list)
        mx = -1
        def dfs(root, depth):
            if not root:
                return
            res[depth].append(root.val)
            dfs(root.left, depth + 1)
            dfs(root.right, depth + 1)
            nonlocal mx
            mx = max(mx, depth)
        dfs(root, 0)
        fin = []
        for i in range(mx + 1):
            fin.append(res[i])
        return fin
        