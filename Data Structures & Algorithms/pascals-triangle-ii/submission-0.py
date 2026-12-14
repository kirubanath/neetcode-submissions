class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        
        prev = [1]

        if not rowIndex:
            return prev

        for i in range(rowIndex+1):
            row = [1]*(i+1)

            for j in range(1,len(row)-1):
                row[j] = prev[j-1] + prev[j]
            
            prev = row
        
        return prev
