class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        
        Rows = len(grid)
        Cols = len(grid[0])

        def is_valid(r,c):
            if min(r,c) <0 or r > Rows-1 or c > Cols-1:
                return False
            
            return True
        
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        visited = set()

        def dfs(r,c):

            if not is_valid(r,c) or grid[r][c] == 1 or (r,c) in visited:
                return 0
            
            if r == Rows-1 and c == Cols-1:
                return 1
            
            paths = 0
            visited.add((r,c))

            for dr,dc in directions:
                paths += dfs(r+dr, c+dc)
            
            visited.remove((r,c))
            return paths
        
        return dfs(0,0)