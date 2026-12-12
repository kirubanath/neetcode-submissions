class Solution:
    def rotateTheBox(self, boxGrid: List[List[str]]) -> List[List[str]]:
        ROWS,COLS = len(boxGrid), len(boxGrid[0])

        # Move things in place
        for r in range(ROWS):
            
            # Two pointers, moving from the back of the array
            i = COLS-1
            for c in reversed(range(COLS)):
                # if its a rock : swap with the empty space
                if boxGrid[r][c] == "#":
                    boxGrid[r][c], boxGrid[r][i] = boxGrid[r][i], boxGrid[r][c]
                    i-=1

                # if its a obstacle : move the empty space pointer
                elif boxGrid[r][c] == "*":
                    i = c-1



        # Rotate and put in the result
        res = []
        # col becomes rows
        # row processed in reverse order

        for c in range(COLS):
            new_row = []
            for r in reversed(range(ROWS)):
                new_row.append(boxGrid[r][c])
            res.append(new_row)



        return res
        
