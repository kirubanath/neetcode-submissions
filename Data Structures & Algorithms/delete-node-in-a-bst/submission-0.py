# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minVal(self,root):
        node = root
        while node.left:
            node = node.left
        return node.val

    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        
        # Base case
        if not root:
            return
        

        # Search for the node:
        if root.val < key:
            root.right = self.deleteNode(root.right,key)
        elif root.val > key:
            root.left = self.deleteNode(root.left,key)
        
        # When found replace with appropriate node and delete the duplicate node
        else:

            # case 1 : one or no children
            if not root.left:
                root = root.right
            elif not root.right:
                root = root.left
            
            # case 2: two children
            else:

                # Either find max in left subtree or min in the right subtree
                minval = self.minVal(root.right)
                
                # swap the values
                root.val = minval

                # delete the duplicate in the right tree
                root.right = self.deleteNode(root.right,minval)
        
        # Return the root at the end
        return root

        
