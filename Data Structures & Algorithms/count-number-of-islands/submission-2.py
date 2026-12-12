"""
if its a 1 use search to get the island mapped
"""
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        Rows = len(grid)
        Cols = len(grid[0])

        def is_valid(r,c):
            if min(r,c) < 0 or r > Rows-1 or c > Cols-1:
                return False
            return True
        
        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        visited    = set()
        
        def visit_island(row,col): # BFS 

            que = deque([(row,col)])

            while que:
                r,c = que.popleft()

                for dr,dc in directions:
                    nr,nc = r+dr, c+dc

                    if is_valid(nr,nc) and grid[nr][nc] =='1' and (nr,nc) not in visited:
                        visited.add((nr,nc))
                        que.append((nr,nc))

        islands = 0
        for r in range(Rows):
            for c in range(Cols):

                # check if its a new island
                if grid[r][c] == '1' and (r,c) not in visited:

                    # visit that isalnd
                    visited.add((r,c))

                    # mark the entire island visited so we dont repeat
                    visit_island(r,c)

                    # increment the island count:
                    islands+=1
        
        return islands

