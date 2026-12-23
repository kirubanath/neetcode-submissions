class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for v1,v2 in edges:
            adj[v1].append(v2)
            adj[v2].append(v1)
        
        visited = set()
        
        def bfs(node):

            que = deque()
            que.append(node)

            while que:
                node = que.popleft()
                
                for n in adj[node]:
                    if n not in visited:
                        visited.add(n)
                        que.append(n)
        
        count = 0
        for i in range(n):
            if i not in visited:
                count+=1
                visited.add(i)
                bfs(i)
        
        return count

