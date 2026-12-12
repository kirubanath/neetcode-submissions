class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        # Build the graph using adjaceny list
        graph = defaultdict(list)
        for c,p in prerequisites:
            graph[c].append(p)

        visited = set()
        def check_course(course):

            # if the course was already in the path: -> loop
            if course in visited:
                return False
            
            # There are no prereq for this course:
            if not graph[course]:
                return True
            
            # visit the course:
            visited.add(course)

            # check all its prereq
            for pre in graph[course]:

                # if any one of them loops or fails:
                if not check_course(pre):
                    return False
            
            # now we know this course can be completed
            graph[course] = [] # we can remove pre requisits and say we already know this can be done

            # backtracking
            visited.remove(course)

            return True

        for c in range(numCourses):
            if not check_course(c):
                return False
        
        return True







