class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        def quickselect(l,r):

            swap = l

            for i in range(l,r):
                if nums[i] <= nums[r]:
                    nums[i],nums[swap] = nums[swap],nums[i]
                    swap+=1
            
            nums[swap],nums[r] = nums[r],nums[swap]

            if swap == len(nums) - k:
                return nums[swap]
            
            if swap < len(nums) - k:
                return quickselect(swap+1,r)
            
            return quickselect(l,swap-1)
        
        return quickselect(0,len(nums)-1)

