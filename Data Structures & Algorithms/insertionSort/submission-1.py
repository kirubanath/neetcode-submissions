# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:

        if not pairs:
            return []
        
        res = [pairs.copy()]
        
        if len(pairs) < 2:
            return res
        
        for i in range(1,len(pairs)):
            # Start at the prev elem
            j = i-1

            # Keep swapping till nothing to do
            while j>=0 and pairs[j].key > pairs[j+1].key:
                
                # Swap
                pairs[j+1],pairs[j] = pairs[j], pairs[j+1]

                # decrease j
                j-=1

                
            
            # Copy the result to the output
            res.append(pairs.copy())
        
        return res


