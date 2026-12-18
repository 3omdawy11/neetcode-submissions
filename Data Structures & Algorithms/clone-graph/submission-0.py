"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        adjList = []
        visited = {}
        def dfs(node):
            if node.val in visited:
                return visited[node.val]

            #print(node.val)
            parent = Node(node.val) 
            
            visited[parent.val] = parent

            for n in node.neighbors:
                parent.neighbors.append(dfs(n))
        
            return parent
        print(node)
        
        return dfs(node) if node != None else None
        