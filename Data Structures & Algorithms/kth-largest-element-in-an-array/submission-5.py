"""
Optimal QuickSelect
"""

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # lets sort in descending order
        targetIdx = k-1 

        def partition(l,r):
            # l,mid,r -> set this desc order
            mid = (l+r)//2

            if nums[l] < nums[mid]:
                nums[l],nums[mid] = nums[mid],nums[l]
            
            if nums[mid] < nums[r]:
                nums[mid],nums[r] = nums[r],nums[mid]
            
            if nums[l] < nums[mid]:
                nums[l],nums[mid] = nums[mid],nums[l]
            
            # swap mid and l+1
            nums[l+1],nums[mid] = nums[mid],nums[l+1]

            # Now l+1 is the pivot -> we selected the median as the pivot
            i = l+1
            j = r

            while i <= j:

                # move i
                while nums[i+1] > nums[l+1]:
                    i+=1

                # move j
                while nums[j-1] < nums[l+1]:
                    j-=1
                
                # if they already crossed each other:
                if i+1 > j-1:
                    break

                # swap
                nums[i+1],nums[j-1] = nums[j-1],nums[i+1]
                i+=1
                j-=1
            
            nums[l+1],nums[j-1] = nums[j-1],nums[l+1]

            return j-1
        
        def quickSelect(l,r):
            if r-l <2:
                if nums[r] > nums[l]:
                    nums[l],nums[r] = nums[r],nums[l]

                if l == targetIdx:
                    return nums[l]
                
                if r == targetIdx:
                    return nums[r]


            # partition using pivot and get the index
            pivotIdx = partition(l,r)

            if pivotIdx ==  targetIdx:
                return nums[pivotIdx]
            
            if pivotIdx < targetIdx:
                return quickSelect(pivotIdx+1, r)
            
            if pivotIdx > targetIdx:
                return quickSelect(l,pivotIdx-1)
        
        return quickSelect(0,len(nums)-1)

