class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        counter = [0,0,0] # since there are only 3 colors

        # We can use bucket sort!

        # count:
        for n in nums:
            counter[n]+=1
        
        
        i=0
        for color in [0,1,2]:
            for _ in range(counter[color]):
                nums[i] = color
                i+=1
        

