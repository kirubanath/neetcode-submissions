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
            
            # Get the cur sum
            cur_sum = prev_sum + root.val

            # Check if this is a leaf:
            if not root.left and not root.right and cur_sum == targetSum:
                return True
            
            # left tree:
            if root.left and dfs(root.left,cur_sum):
                return True
            
            # right tree:
            if root.right and dfs(root.right,cur_sum):
                return True
            
            return False
        
        return dfs(root,0)