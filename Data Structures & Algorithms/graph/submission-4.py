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
        
        def dfs(src,dst):
            if src not in self.mp:
                return False

            if dst in self.mp[src]:
                return True

            visited.add(src)

            for n in self.mp[src]:
                if n not in visited and dfs(n,dst):
                    return True
            
            return False
        
        return dfs(src,dst)

            


