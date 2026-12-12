class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        Rows = len(grid)
        Cols = len(grid[0])

        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        
        def is_valid(r,c):
            if min(r,c) <0 or r > Rows-1 or c > Cols-1:
                return False
            
            return True
        
        self.marea = 0
        self.area  = 0

        def visit_island(r,c):# DFS
            if not is_valid(r,c) or grid[r][c] !=1:
                return 
            
            # visit:
            grid[r][c] = -1
            self.area+=1

            for dr,dc in directions:
                visit_island(r+dr,c+dc)
        

        for r in range(Rows):
            for c in range(Cols):

                if grid[r][c] == 1:
                    self.area = 0
                    visit_island(r,c)
                    self.marea = max(self.marea,self.area)
        return self.marea

            

