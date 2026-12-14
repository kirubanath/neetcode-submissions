# BFS
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {x:set() for x in range(numCourses)}
        next_course = {x:set() for x in range(numCourses)}

        # Graph is still same as dfs
        
        for course, preq in prerequisites:
            graph[course].add(preq)
            next_course[preq].add(course)
        
        # We can track number of courses done
        courses_done = 0

        que = deque()

        # We add all the courses with preq to the que first 
        for course in graph:
            if not graph[course]:
                que.append(course)
        
        while que:
            course = que.popleft()


            # we can finish this course now
            courses_done +=1

            # We can reduce the dep of all the courses that depend on this:
            for n in next_course[course]:
                graph[n].remove(course)
                if not graph[n]:
                    que.append(n)
        
        return courses_done == numCourses




        

        