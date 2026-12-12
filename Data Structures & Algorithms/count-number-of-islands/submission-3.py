class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        Rows = len(grid)
        Cols = len(grid[0])
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        visited = set()

        def is_valid(r,c):
            if min(r,c) < 0 or r > Rows-1 or c > Cols-1:
                return False
            return True
        
        def visit_island(r,c): # DFS
            if not is_valid(r,c) or grid[r][c] !='1' or (r,c) in visited:
                return 

            visited.add((r,c))

            for dr,dc in directions:
                visit_island(r+dr,c+dc)
        
        islands = 0
        for r in range(Rows):
            for c in range(Cols):
                if grid[r][c] == '1' and (r,c) not in visited:
                    islands+=1
                    visit_island(r,c)
        
        return islands

