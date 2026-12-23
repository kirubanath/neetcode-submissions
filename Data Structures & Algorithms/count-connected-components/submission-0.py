class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = {x:[] for x in range(n)}
        for src,dst in edges:
            graph[src].append(dst)
            graph[dst].append(src)
        
        visited = set()
        def visit(i):
            if i in visited:
                return 

            visited.add(i)
            
            # visit all its neighbours:
            for nb in graph[i]:
                visit(nb)
        
        count = 0
        for i in range(n):
            if i not in visited:
                count+=1
                visit(i)
        
        return count
