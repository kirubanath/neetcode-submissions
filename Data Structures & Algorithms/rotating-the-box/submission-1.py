"""
Same idea of sol 1 but instead of moving in place and then putting in the output we do it all in one go!

[r][c] in original becomes [c][(Rows-1) - r]
"""
class Solution:
    def rotateTheBox(self, boxGrid: List[List[str]]) -> List[List[str]]:
        
        Rows, Cols = len(boxGrid), len(boxGrid[0])
        
        # initialize the result with the rotated shape:
        res = [["."]*Rows for _ in range(Cols)]

        # Go through the same sawpping algo but instead of swapping put it in the res!
        for r in range(Rows):
            i = Cols-1
            for c in reversed(range(Cols)):

                if boxGrid[r][c] == "#":

                    # Original:
                    # boxGrid[r][i] gets boxGrid[r][c]
                    res[i][Rows-1-r] = boxGrid[r][c]
                    i-=1


                elif boxGrid[r][c] == "*":
                    # Just note it down:
                    # Original is [r][c]
                    res[c][Rows-1-r] = "*"
                    
                    # originally we just needed to update the i
                    i = c-1





        return res
