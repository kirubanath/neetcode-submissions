class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        
        
        s_count = Counter(students)

        
        for s in sandwiches:

            if s == 0:
                if s_count[0] > 0:
                    s_count[0] -=1
                else:
                    break
            
            else:
                if s_count[1] > 0:
                    s_count[1] -=1
                else:
                    break
        
        return s_count[0] + s_count[1]
