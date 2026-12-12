"""
Inorder -> sorted array

"""

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        count = k
        res = None

        def inorder(root):
            
            # Base case : nothing to do
            if not root:
                return
            
            inorder(root.left)

            #process the node -> here just update the count!
            nonlocal count
            nonlocal res

            count-=1
            if count == 0: # when count falls to 0 that means we found the kth smallest! 
                res = root.val
            
            inorder(root.right)
        
        inorder(root)
        
        return res 

            
