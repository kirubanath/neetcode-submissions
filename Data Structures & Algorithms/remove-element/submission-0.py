class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        insert_index = 0

        for lookup_index in range(len(nums)):
            if nums[lookup_index] != val:
                nums[insert_index] = nums[lookup_index]
                insert_index +=1
        
        return insert_index