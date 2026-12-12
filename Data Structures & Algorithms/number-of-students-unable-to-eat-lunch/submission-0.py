class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        
        count_1 = 0
        count_0 = 0

        for s in students:
            if s == 0:
                count_0 +=1
            else:
                count_1 +=1
        
        for s in sandwiches:

            if s == 0:
                if count_0 > 0:
                    count_0 -=1
                else:
                    break
            
            else:
                if count_1 > 0:
                    count_1 -=1
                else:
                    break
        
        return count_0 + count_1
