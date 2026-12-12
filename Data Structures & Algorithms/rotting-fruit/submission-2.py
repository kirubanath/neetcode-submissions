class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        Rows = len(grid)
        Cols = len(grid[0])

        fresh_count = 0
        rotten_indices = []
        
        def is_valid(r,c):
            if min(r,c) <0 or r > Rows-1 or c > Cols-1:
                return False
            return True
        directions = [(1,0),(0,1),(-1,0),(0,-1)]

        for r in range(Rows):
            for c in range(Cols):
                if grid[r][c] == 1:
                    fresh_count+=1
                elif grid[r][c] ==2:
                    rotten_indices.append((r,c))
        

        que = deque(rotten_indices)
        minutes = 0
        while que:
            time_elapsed = False

            for _ in range(len(que)):

                # Take out a rotten index:
                r,c = que.popleft()

                # check all its neighbours to rot:
                for dr,dc in directions:
                    nr,nc = r+dr,c+dc

                    # check if they are fresh
                    if is_valid(nr,nc) and grid[nr][nc] == 1:

                        # rot these
                        grid[nr][nc] =2

                        # decrease the fresh count:
                        fresh_count-=1

                        # add to que
                        que.append((nr,nc))

                        # Time was required:
                        time_elapsed = True
                
            # End of a minute:
            if time_elapsed:
                minutes+=1
                
                
        
        # if all the fresh counts have rotten:
        if not fresh_count:
            return minutes
        
        # fresh oranges are still remaning:
        return -1
        


