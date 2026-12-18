"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        visited = {}
        def dfs(node):
            rep = Node(node.val)
            visited[node] = rep
            rep.neighbors = [dfs(neighbor) if neighbor not in visited else visited[neighbor] for neighbor in node.neighbors] 
            return rep
        return dfs(node)