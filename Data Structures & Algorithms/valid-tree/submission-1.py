"""
If there is a cycle and we can visit all the nodes then its not a valid Tree

Visit a node and consider other than the parent all the next node as children and if they are already visited then there is a cycle
"""
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = [[] for _ in range(n)]
        for v1,v2 in edges:
            adj[v1].append(v2)
            adj[v2].append(v1)

        
        visited = set()
        que = deque()
        
        # We can start from anywhere:
        que.append((0,None))

        while que:
            node,parent = que.popleft()
            visited.add(node)
            for child in adj[node]:

                # No need to check the parent
                if child == parent:
                    continue
                
                # Do we have a loop?
                if child in visited:
                    return False
                
                que.append((child,node))
 
        return len(visited) == n

