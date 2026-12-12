# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        
        def dfs(root,prev_sum):
            if not root:
                return False
            
            cur_sum = root.val + prev_sum

            if not root.left and not root.right and cur_sum == targetSum:
                return True
            
            if root.left and dfs(root.left, cur_sum):
                return True
            
            if root.right and dfs(root.right, cur_sum):
                return True
            
            return False
        
        return dfs(root,0)
            

