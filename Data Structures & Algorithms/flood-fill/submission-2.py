class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        
        # Base case:
        if image[sr][sc] == color:
            return image

        Rows, Cols = len(image), len(image[0])
        src_color = image[sr][sc]
        directions = [(-1,0),(1,0),(0,-1),(0,1)]

        def is_valid(r,c):
            if min(r,c) < 0 or r>Rows-1 or c>Cols-1:
                return False
            return True

        def dfs(r,c):
            if not is_valid(r,c) or  image[r][c] != src_color:
                return 
            
            # visit the index:
            image[r][c] = color

            # visit its children:
            for dr,dc in directions:
                dfs(r+dr,c+dc)
        
        dfs(sr,sc)
        return image
