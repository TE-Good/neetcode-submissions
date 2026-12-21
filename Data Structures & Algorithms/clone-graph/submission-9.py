"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        memo = {}

        def cloneNode(node):
            if node in memo:
                return memo[node]
            if node is None:
                return None

            clone = Node(node.val)
            memo[node] = clone
            for nei in node.neighbors:
                clone.neighbors.append(cloneNode(nei))

            return clone
        return cloneNode(node)

        