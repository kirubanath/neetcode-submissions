"""
Solution 1 TLE becuase evertime we recalculating the index from inorder
Use hashmap

Also we are using list slicing which is wasting space
"""

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        mp = {val:idx for idx,val in enumerate(inorder)}
        self.root_idx = 0 

        def build(l,r):
            if r < l:
                return
            
            # Create the root:
            root_val = preorder[self.root_idx]
            root = TreeNode(root_val)
            
            # Update the next 
            self.root_idx+=1

            # Find the idx for the left and right division
            division_idx = mp[root_val]


            # Build the left and right subtrees
            root.left = build(l,division_idx-1)
            root.right = build(division_idx+1,r)
            
            return root
            

        
        root = build(0,len(inorder)-1)
        return root
