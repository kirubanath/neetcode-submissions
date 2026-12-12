class MinHeap:
    
    def __init__(self):
        self.heap = [0]

    def push(self, val: int) -> None:

        # Add it at the end:
        self.heap.append(val)

        # percolate up
        i = len(self.heap) -1

        while i//2 > 0:
            if self.heap[i//2] > self.heap[i]:
                self.heap[i//2],self.heap[i] = self.heap[i],self.heap[i//2]
            i = i//2


    def pop(self) -> int:
        
        if len(self.heap) < 2:
            return -1
        
        top_elem = self.heap[1]

        #swap the top_elem with the last elem
        self.heap[1],self.heap[-1] = self.heap[-1],self.heap[1]

        # pop the last elem
        self.heap.pop()

        # percolate down
        i = 1
        while i<len(self.heap):
            
            # check for right child
            if 2*i+1 < len(self.heap) and self.heap[2*i+1] < self.heap[2*i] and self.heap[2*i+1] < self.heap[i]:
                self.heap[i],self.heap[2*i+1] = self.heap[2*i+1],self.heap[i]
                i = 2*i+1

            # check for left child
            elif 2*i < len(self.heap) and self.heap[2*i] < self.heap[i]:
                self.heap[i],self.heap[2*i] = self.heap[2*i], self.heap[i] 
                i= 2*i

            # Nothing to do more
            else:
                break


        return top_elem
        
        

    def top(self) -> int:
        if len(self.heap) < 2:
            return -1

        return self.heap[1]
        

    def heapify(self, nums: List[int]) -> None:
        
        # Initialize heap with nums
        self.heap = [0] + nums

        # We just need to start at the middle of the array and for every index percolate down
        cur = (len(self.heap)-1)//2

        while cur > 0:
            i = cur

            while i < len(self.heap):

                if 2*i + 1 < len(self.heap) and self.heap[2*i+1] < self.heap[i] and self.heap[2*i + 1] < self.heap[2*i]:
                    self.heap[2*i+1],self.heap[i] = self.heap[i],self.heap[2*i+1]
                    i = 2*i+1
                
                elif 2*i < len(self.heap) and self.heap[2*i] < self.heap[i]:
                    self.heap[2*i],self.heap[i] = self.heap[i],self.heap[2*i]
                    i = 2*i
                
                else:
                    break
            
            cur -=1
    



        
        