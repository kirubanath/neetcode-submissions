# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        
        def dfs(root,prev_total):
            if not root:
                return False
            
            total = root.val + prev_total
            if not root.left and not root.right and total == targetSum:
                return True
            
            if root.left and dfs(root.left,total):
                return True
            
            if root.right and dfs(root.right, total):
                return True
            
            return False
        
        return dfs(root,0)

            
