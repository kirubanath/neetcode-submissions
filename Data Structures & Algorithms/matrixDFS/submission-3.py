class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        Rows = len(grid)
        Cols = len(grid[0])

        def is_valid(r,c):
            if min(r,c) < 0 or r > Rows-1 or c > Cols-1:
                return False
            return True
        
        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        
        # Running path map to avoid loop in one path
        visited = set()

        def dfs(r,c):

            # check if the index is valid or already visited in this run-> we reached a dead end
            if not is_valid(r,c) or grid[r][c] ==1 or (r,c) in visited:
                return 0

            # check if the index is the end -> We made it out
            if r == Rows-1 and c == Cols-1:
                return 1

            # initialize path count from this valid index
            paths = 0

            # add this node to visited
            visited.add((r,c))

            # check all its children and add their counts
            for dr,dc in directions:
                paths += dfs(r+dr,c+dc)

            # remove from visited to allow exploration from the parent
            visited.remove((r,c))

            return paths
        

        return dfs(0,0)