class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:

        graph = {x:[] for x in range(n)}
        for start,end,edge in edges:
            graph[start].append((edge,end)) # We are using a list since there might be multiple edges to the same node from the same source!
        
        distMap = {x:-1 for x in range(n)}
        minHeap = [(0,src)]
        
        
        while minHeap:

            dist_from_src, node = heapq.heappop(minHeap)
            

            # Have we already processed this node? -> Move on
            if distMap[node] != -1:
                continue
            
            # Add the dist_from_src for this node
            distMap[node] = dist_from_src

            # Add all its neighbours to the heap
            for edge,neighbour in graph[node]:
                heapq.heappush(minHeap,(dist_from_src+edge, neighbour))
        
        return distMap


