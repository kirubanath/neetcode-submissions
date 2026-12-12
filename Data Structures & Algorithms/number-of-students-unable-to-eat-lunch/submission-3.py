class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        
        
        s_count = Counter(students)

        
        for s in sandwiches:
            if s_count[s] > 0:
                s_count[s]-=1
            else:
                break
        
        return s_count[0] + s_count[1]
