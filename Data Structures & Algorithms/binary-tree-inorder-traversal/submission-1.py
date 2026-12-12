# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        
        res = []

        if not root:
            return res
        

        stack = [root]
        processed = set()

        while stack:

            top = stack[-1]

            # check and process left
            if top.left and top.left not in processed:
                stack.append(top.left)
                continue

            # process the node and add the right to the stack
            node = stack.pop()
            res.append(node.val)
            processed.add(node)
            if node.right:
                stack.append(node.right)
        
        return res
            

            



