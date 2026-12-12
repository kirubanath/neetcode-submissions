# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        count = k
        stack = [root]
        processed = set()

        while stack:
            top = stack[-1]

            if top.left and top.left not in processed:
                stack.append(top.left)
                continue
            
            node = stack.pop()
            count -=1
            if count == 0:
                return node.val
            processed.add(node)
            
            if node.right and node.right not in processed:
                stack.append(node.right)
        
        