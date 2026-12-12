class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        
        # Base case without checking:
        if grid[0][0] !=0 or grid[-1][-1] !=0:
            return -1
        
        Rows = len(grid)
        Cols = len(grid[0])

        # 8 directions including diagonal!
        directions = [(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)]

        # set to filter out visited cells
        visited = set()

        def is_valid(r,c):
            if min(r,c) < 0 or r > Rows-1 or c > Cols-1:
                return False
            return True
        

        que = deque([(0,0)])
        visited.add((0,0))
        length = 1

        while que:
            for _ in range(len(que)):
                r,c = que.popleft()

                # check if we reached the end:
                if r == Rows-1 and c == Cols-1 and grid[r][c] == 0:
                    return length

                # visit all the children and add
                for dr,dc in directions:
                    nr,nc = r+dr, c+dc

                    if is_valid(nr,nc) and grid[nr][nc] == 0 and (nr,nc) not in visited:
                        que.append((nr,nc))
                        visited.add((nr,nc))
            length+=1
        return -1

                
