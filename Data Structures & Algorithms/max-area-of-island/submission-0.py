class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        Rows = len(grid)
        Cols = len(grid[0])
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        visited = set()

        def is_valid(r,c):
            if min(r,c) < 0 or r > Rows-1 or c > Cols-1:
                return False
            return True
        
        maxArea = 0
        curArea = 0

        def visit_island(row,col):
            nonlocal maxArea, curArea

            que = deque([(row,col)])

            while que:
                r,c = que.popleft()

                for dr,dc in directions:
                    nr,nc = r+dr, c+dc

                    if is_valid(nr,nc) and grid[nr][nc] ==1 and (nr,nc) not in visited:
                        curArea+=1
                        visited.add((nr,nc))
                        que.append((nr,nc))

        

        for r in range(Rows):
            for c in range(Cols):

                # new island
                if grid[r][c] == 1 and (r,c) not in visited:
                    visited.add((r,c))
                    curArea = 1
                    visit_island(r,c)
                    maxArea = max(maxArea, curArea)
        
        return maxArea


        