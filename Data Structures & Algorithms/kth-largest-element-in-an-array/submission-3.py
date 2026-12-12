class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        # Index of the Kth largest in the sorted array :
        targetIdx = len(nums)-k

        # Select the pivot
        l = 0
        r = len(nums)-1 # Pivot is the last elem
        

        while l <=r:
            swapIdx = l
            
            # Move the elements
            for i in range(l,r):
                if nums[i] <= nums[r]:
                    nums[swapIdx],nums[i] = nums[i],nums[swapIdx]
                    swapIdx+=1
            
            # Swap the pivot and chech the idx
            nums[swapIdx],nums[r] = nums[r],nums[swapIdx]

            if swapIdx == targetIdx:
                return nums[swapIdx]
            
            if swapIdx < targetIdx:
                l = swapIdx+1
            else:
                r = swapIdx-1

       