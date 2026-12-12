# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        res = []
        if not root:
            return res
        
        que = deque([(root,0)])
        res.append(root.val)

        while que:
            node,level = que.popleft()

            # check if the level is already in the res:
            if level < len(res):

                # replace the value with the new value:
                res[level] = node.val
            
            # if not create a new level
            else:
                res.append(node.val)
            
            if node.left:
                que.append((node.left, level+1))
            if node.right:
                que.append((node.right,level+1))
        
        return res



