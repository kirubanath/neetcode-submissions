class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        
        i,j = 0,0
        M = m

        while i < M and j < n:
            if nums1[i] <= nums2[j]:
                i+=1
            
            else:
                # Extend the array
                M+=1

                # Swap elements to make space
                for k in reversed(range(i+1,M)):
                    nums1[k] = nums1[k-1]
                
                # Copy nums2 now to the proper slot
                nums1[i] = nums2[j]

                # Increment
                i+=1
                j+=1

        while j <n:
            nums1[i] = nums2[j]
            i+=1
            j+=1
        
                

        
                