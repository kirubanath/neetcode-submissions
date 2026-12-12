class Graph:
    
    def __init__(self):
        self.mp = {}


    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.mp:
            self.mp[src] = set()
        
        if dst not in self.mp:
            self.mp[dst] = set()
        
        self.mp[src].add(dst)


    def removeEdge(self, src: int, dst: int) -> bool:

        if src in self.mp and dst in self.mp[src]:
            self.mp[src].remove(dst)
            return True

        return False


    def hasPath(self, src: int, dst: int) -> bool:
        # BFS or DFS

        visited = set()
        que = deque([src])
        visited.add(src)
        

        while que:
            v = que.popleft()

            if v not in self.mp: # no edges 
                continue

            if dst in self.mp[v]:
                return True
            
            for n in self.mp[v]:
                
                if n not in visited:
                    que.append(n)

        return False
            


