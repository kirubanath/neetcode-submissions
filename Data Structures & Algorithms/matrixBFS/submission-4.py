class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        # Base case:
        if grid[0][0] !=0:
            return -1

        Rows = len(grid)
        Cols = len(grid[0])
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        visited = set()

        def is_valid(r,c):
            if min(r,c) < 0 or r > Rows-1 or c > Cols-1:
                return False
            return True

        length = 0
        que = deque([(0,0)])
        visited.add((0,0))

        while que:
            for _ in range(len(que)):
                r,c = que.popleft()

                if r == Rows-1 and c == Cols-1 and grid[r][c] == 0:
                    return length
                
                for dr,dc in directions:
                    nr,nc = r+dr, c+dc

                    if is_valid(nr,nc) and grid[nr][nc] == 0 and (nr,nc) not in visited:
                        que.append((nr,nc))
                        visited.add((nr,nc))
            length+=1
        
        return -1


