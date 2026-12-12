# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []

        if not root:
            return res

        que = deque([(root,0)])

        while que:
            node,level = que.popleft()

            # check if level is already present
            if level < len(res):
                res[level].append(node.val)

            # else append:
            else:
                res.append([node.val])
            
            if node.left:
                que.append((node.left, level+1))
            
            if node.right:
                que.append((node.right, level+1))
        
        return res
