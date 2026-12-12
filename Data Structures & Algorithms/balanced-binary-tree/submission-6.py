# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        
        stack = [root]
        mp = {None:0}

        while stack:

            top = stack[-1]

            # can this be processed?
            if top.left and top.left not in mp:
                stack.append(top.left)
            
            elif top.right and top.right not in mp:
                stack.append(top.right)
            
            # Yes it can be processed
            else:
                node = stack.pop()
                left_height = mp[node.left]
                right_height = mp[node.right]
                
                # check if not balanced:
                if abs(left_height - right_height) > 1:
                    return False
                
                mp[node] = 1 + max(left_height, right_height)
            
        
        return True

