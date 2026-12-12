# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        res = True

        def height(root):
            if not root:
                return 0
            
            nonlocal res

            left_height = height(root.left)
            right_height = height(root.right)

            if abs(left_height-right_height) > 1:
                res = False

            return 1 + max(left_height, right_height)
        
        height(root)

        return res