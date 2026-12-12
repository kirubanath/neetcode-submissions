class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        def rec_func(index):
            
            # Base case:
            if index == -1:
                res.append([])
                return 
            
            # Call rec_func on index -1
            rec_func(index-1)

            # append to rec_func
            for i in range(len(res)):
                subset = res[i].copy()
                subset.append(nums[index])
                res.append(subset)
            return 
        
        rec_func(len(nums)-1)
        return res

            
