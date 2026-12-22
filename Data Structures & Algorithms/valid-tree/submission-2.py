class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        adj = [[] for _ in range(n)]
        for v1,v2 in edges:
            adj[v1].append(v2)
            adj[v2].append(v1)
        
        visited = set()
        def dfs(node,parent):
            if node in visited:
                return False
            
            visited.add(node)

            for n in adj[node]:
                if n == parent:
                    continue
                
                if not dfs(n,node):
                    return False
            return True
                
        return dfs(0,-1) and len(visited) == n