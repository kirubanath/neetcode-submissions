# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        new_node = TreeNode(val)

        if not root:
            return new_node
         
        # Find the slot
        node   = root
        parent = None 
        while node:
            parent = node
            if node.val <= val:
                node = node.right
            else:
                node = node.left
        
        # Put the node
        if parent.val <= val:
            parent.right = new_node
        else:
            parent.left = new_node
        
        return root


        