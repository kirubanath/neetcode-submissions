"""
Think of it like a graph
For every position in the graph if we can reach an end state then true
If not it loops then false!

We can represent the graph using hashmap -> adjacency list!
"""
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        # Initialize the prerequisites map
        preMap = defaultdict(list)

        for c,p in prerequisites:
            preMap[c].append(p)
        
        # Memoisation
        can_be_completed = [False]*numCourses

        # Running set to detect loop in a path
        visited = set()

        def dfs(course):
            # Base case 1
            # If the course if already visited in the path -> loop:
            if course in visited:
                return False

            # Base case 2:
            # No prerequisite or already we know it can be completed
            if not preMap[course] or can_be_completed[course]:
                can_be_completed[course] = True
                return True
            
            visited.add(course)

            for pre in preMap[course]:
                if not dfs(pre):
                    return False
            
            visited.remove(course)

            # now we know this course can be completed
            can_be_completed[course] = True
            return True
        
        for course in range(numCourses):
            if not dfs(course):
                return False
        
        return True
        
