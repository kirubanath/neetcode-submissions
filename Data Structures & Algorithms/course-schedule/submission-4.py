class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # First build the graph
        graph = {x:[] for x in range(numCourses)}
        for course, preq in prerequisites:
            graph[course].append(preq)
        
        visited = set()
        
        def dfs(course):
            # Base case: The course can be completed
            if not graph[course]:
                return True
            
            # Another base case: if the course is already in visited -> loop:
            if course in visited:
                return False

            # Visit the course
            visited.add(course)

            # visit all its prerequisits:
            for preq in graph[course]:
                if not dfs(preq):
                    return False

            # visited.remove(course)

            # Now we know it can be completed: -> Remove preq
            graph[course] = [] 
            return True


        
        for course in range(numCourses):
            if not dfs(course):
                return False
        
        return True