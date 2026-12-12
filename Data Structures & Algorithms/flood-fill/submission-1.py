class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        # Limits:
        Rows = len(image)
        Cols = len(image[0])

        # source color:
        src_color = image[sr][sc]

        # directions:
        direction = [(-1,0),(1,0),(0,-1),(0,1)]

        # index bound check:
        def is_valid(r,c):
            if min(r,c) < 0 or r > Rows-1 or c > Cols-1:
                return False
            return True
        
        # Visited set to prevent duplicates and infinite loop:
        visited = set()

        def dfs(r,c):

            # spread out in directions:
            for dr,dc in direction:
                nr,nc = r+dr,c+dc

                if not is_valid(nr,nc) or image[nr][nc] != src_color or (nr,nc) in visited:
                    continue
                
                # Visit the node
                image[nr][nc] = color
                visited.add((nr,nc))

                # dfs its children
                dfs(nr,nc)

        # visit the source:
        image[sr][sc] = color
        visited.add((sr,sc))

        # Do the DFS
        dfs(sr,sc)

        # Image was modified in place
        return image