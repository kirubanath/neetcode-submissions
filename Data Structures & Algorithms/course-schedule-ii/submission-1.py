class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        graph = {c:[] for c in range(numCourses)}
        for c,p in prerequisites:
            graph[c].append(p)
        
        output = []
        visit,cycle = set(),set()

        def dfs(course):
            if course in cycle:
                return False
            
            if course in visit:
                return True
            
            cycle.add(course)
            for p in graph[course]:
                if not dfs(p):
                    return False
            cycle.remove(course)
            visit.add(course)
            output.append(course)
            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return []
        
        return output
