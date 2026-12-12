# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:

        def sort(array,start,end):
            if end-start <1:
                return
            
            pivot = end

            slot = start
            for i in range(start,end):

                # fill the left half
                if array[i].key < array[pivot].key:
                    array[slot],array[i] = array[i],array[slot]
                    slot+=1
            
            # move poivot to the proper slot
            array[slot],array[pivot] = array[pivot],array[slot]

            # do the sorting of the left and right half
            sort(array,start,slot-1)
            sort(array,slot+1,end)
        
        start = 0
        end = len(pairs)-1

        sort(pairs,start,end)
        return pairs
                



            

         