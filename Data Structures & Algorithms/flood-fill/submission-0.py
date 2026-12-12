# BFS
class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        # Limits
        Rows = len(image)
        Cols = len(image[0])

        def is_valid(r,c):
            if min(r,c) < 0 or r > Rows-1 or c > Cols-1:
                return False
            return True

        #source color:
        src_color = image[sr][sc]

        # Visit the source node:
        image[sr][sc] = color

        # Add the source node to the que
        que = deque([(sr,sc)])

        # Visit: We need this for the cases where source and new color are same
        visited = set()
        visited.add((sr,sc))


        directions = [(-1,0),(1,0),(0,-1),(0,1)]

        # Run bfs
        while que:
            r,c = que.popleft()

            for dr,dc in directions:

                nr = r+dr
                nc = c+dc
                

                # check if index is valid and proper color:
                if is_valid(nr,nc) and image[nr][nc] == src_color and (nr,nc) not in visited:
                    
                    # visit the node
                    image[nr][nc] = color
                    visited.add((nr,nc))

                    # put in the que
                    que.append((nr,nc))
        
        return image





        
