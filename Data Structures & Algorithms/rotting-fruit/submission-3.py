class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        Rows = len(grid)
        Cols = len(grid[0])
        
        fresh_count = 0
        rotten_indices = []

        directions = [(1,0),(0,1),(-1,0),(0,-1)]

        def is_valid(r,c):
            if min(r,c) < 0 or r > Rows-1 or c > Cols-1:
                return False
            return True
        
        for r in range(Rows):
            for c in range(Cols):
                if grid[r][c] == 1:
                    fresh_count+=1
                elif grid[r][c] == 2:
                    rotten_indices.append((0,(r,c)))
        
        que = deque(rotten_indices)
        time_elapsed = 0

        while que:

            t,(r,c) = que.popleft()
            time_elapsed = max(t,time_elapsed)

            for dr,dc in directions:
                nr,nc= r+dr, c+dc

                if is_valid(nr,nc) and grid[nr][nc] ==1:

                    grid[nr][nc] =2
                    que.append((t+1,(nr,nc)))
                    fresh_count-=1

        if fresh_count:
            return -1
        
        return time_elapsed

        

