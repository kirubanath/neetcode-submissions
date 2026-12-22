class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Course order:
        order = []

        # Course -> Preq
        graph = {x:set() for x in range(numCourses)}
        
        # Course -> What can be done next
        next_course = {x:set() for x in range(numCourses)}

        for course, preq in prerequisites:
            # Add the preq of a course
            graph[course].add(preq)

            # Add the next course that can be checked after a preq
            next_course[preq].add(course)
        

        # Get all the courses with no preq:
        que = deque()
        for course in graph:
            if not graph[course]:
                que.append(course)
        
        while que:

            # Take out a course
            course = que.popleft()

            # This course does not have any dep and can be done now:
            order.append(course)

            # Go to all the next course and reduce the dep on this one:
            for n in next_course[course]:
                graph[n].remove(course)

                # Check if the next course can be taken now
                if not graph[n]:
                    que.append(n)
        
        # If we could not finish all the courses
        if len(order) != numCourses:
            order = []
        
        return order



