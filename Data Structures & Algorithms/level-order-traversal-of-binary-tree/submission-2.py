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
        
        que = deque()
        que.append(root)

        while que:
            res.append([])
            for _ in range(len(que)):
                node = que.popleft()
                res[-1].append(node.val)

                if node.left:
                    que.append(node.left)
                if node.right:
                    que.append(node.right)
        
        return res
        