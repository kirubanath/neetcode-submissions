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
        new_head = Node(val = cur_node.val)

        visited = {}
        visited[cur_node] = new_head

        que = deque([(cur_node)])

        while que:

            cur_node = que.popleft()

            for n in cur_node.neighbors:
                
                # A new node we are seing for the first time 
                if n not in visited:
                    
                    # Add to the new node to explore
                    que.append(n)

                    # Add the new node to visited
                    visited[n] = Node(val = n.val)
                
                # Add the neighbour to the neighbour list of the new graph node:
                visited[cur_node].neighbors.append(visited[n])
        

        return new_head



