"""
Using bfs -> we come from the opp end
"""

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph    = defaultdict(list)
        required = [0]*numCourses

        for c,p in prerequisites:
            graph[p].append(c) # We do the opposite. Completing one leads to the other!
            required[c]+=1 # c requires p. Finally we will have count of how many c needs
        
        # add base courses go into the que first
        que = deque()
        for course in range(numCourses):
            if not required[course]:
                que.append(course)
        
        courses_done = 0
        while que:

            # get the course
            course = que.popleft()
            courses_done+=1

            # We can decrease the req for all the dep courses on this one:
            for dep in graph[course]:
                required[dep]-=1

                # if anything has req 0 that means it can be completed
                if required[dep] == 0:
                    que.append(dep)
        
        return courses_done == numCourses
