class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:

        # Create the adjacency list of the graph
        graph = {x:[] for x in range(n)}

        for edge in edges:
            graph[edge[0]].append((edge[1],edge[2]))
        
        # distance from src to src is 0
        dist_map = {} # also the visited map
        minHeap  = [(0,src)] 

        while minHeap:

            # Take the top
            dist,node = heapq.heappop(minHeap)

            # check if the node was already visited
            if node in dist_map:
                continue
            
            # add the node and its distance to the map
            dist_map[node] = dist

            # get the neighbours and add them to the Heap
            for neighbour,edge in graph[node]:
                heapq.heappush(minHeap, (dist+edge ,neighbour))
        
        # All the nodes that could not be reached:
        for n in graph:
            if n not in dist_map:
                dist_map[n] = -1


        return dist_map   

