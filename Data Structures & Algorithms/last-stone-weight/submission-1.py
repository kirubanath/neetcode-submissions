"""
We can use bucket sort here! since weight is between 1-100
"""
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # buckets = [0]*101
        maxStone = max(stones)
        buckets = [0]*(maxStone+1)
        
        # Put the stones into buckets
        for s in stones:
            buckets[s]+=1
        
        first = second = maxStone
        while first > 0:
            
            # Check if the largest bucket has even number of stones
            if buckets[first]%2 ==0:
                first -=1
                continue
            
            # If above does not satisfy then there is 1 heavy stone remaining
            j = min(first-1,second) # start from next slot and search for opponent [adding second is optimization]

            while j >0 and buckets[j] ==0:
                j-=1
            
            # if there are none left:
            if j ==0 :
                # we have the answer
                return first
            
            second = j
            
            # fight:
            buckets[second]-=1
            buckets[first]-=1
            buckets[first-second]+=1

            # move to the next first
            first = max(second, first-second)
        return first

            

        

        
