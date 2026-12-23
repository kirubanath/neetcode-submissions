class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        if not nums:
            return [[]]

        
        prev_perms = self.permute(nums[1:])
        res = []
        for perm in prev_perms:
            
            # for all the positions:
            for i in range(len(perm)+1):
                new_perm = perm.copy()
                new_perm.insert(i,nums[0])
                res.append(new_perm)
        return res



        
