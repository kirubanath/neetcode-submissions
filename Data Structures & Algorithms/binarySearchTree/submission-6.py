class TreeNode:
    def __init__(self,key,val,left = None, right = None):
        self.key = key
        self.val = val
        self.left= left
        self.right= right

class TreeMap:
    
    def __init__(self):
        self.root = None

    def insert(self, key: int, val: int) -> None:
        new_node = TreeNode(key,val)
        
        if not self.root:
            self.root = new_node
            return 

        node = self.root
        parent = None

        while node:
            parent = node
            if node.key == new_node.key:
                node.val = new_node.val
                return 
                
            elif node.key < new_node.key:
                node = node.right
            else:
                node = node.left
        
        if parent.key <= new_node.key:
            parent.right = new_node
        else:
            parent.left = new_node


    def get(self, key: int) -> int:

        node = self.root

        while node:
            if node.key == key:
                return node.val
            
            if node.key < key:
                node = node.right
            else:
                node = node.left
        
        return -1



    def getMin(self) -> int:
        if not self.root:
            return -1
        
        node = self.root
        while node.left:
            node = node.left
        
        return node.val


    def getMax(self) -> int:
        if not self.root:
            return -1
        
        node = self.root
        while node.right:
            node = node.right
        
        return node.val


    def remove(self, key: int) -> None:
        def findMin(root):
            node = root
            while node and node.left:
                node = node.left
            return node

        def removeKey(root,key):
            if not root:
                return
            if root.key > key:
                root.left = removeKey(root.left,key)
            elif root.key < key:
                root.right = removeKey(root.right,key)
            else:
                if not root.left:
                    return root.right
                elif not root.right:
                    return root.left
                else:
                    rightMinNode = findMin(root.right)
                    
                    root.key = rightMinNode.key
                    root.val = rightMinNode.val

                    root.right = removeKey(root.right, root.key)
            
            return root
 
        self.root = removeKey(self.root,key)



    def getInorderKeys(self) -> List[int]:

        res = []

        def inorder(root):
            if not root:
                return
            
            inorder(root.left)
            res.append(root.key)
            inorder(root.right)
        
        inorder(self.root)
        return res


