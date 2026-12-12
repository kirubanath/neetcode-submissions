"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        if not node:
            return
        
        cur_node = node
        new_head = Node(node.val)

        visited = {cur_node : new_head}
        que = deque([cur_node])

        while que:

            cur_node = que.popleft()

            for n in cur_node.neighbors:
                if n not in visited:
                    que.append(n)
                    visited[n] = Node(val = n.val)

                visited[cur_node].neighbors.append(visited[n])
        
        return new_head
