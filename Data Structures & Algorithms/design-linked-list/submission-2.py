class Node:
    def __init__(self, val, prev = None, next= None):
        self.val = val
        self.prev = prev
        self.next = next


class MyLinkedList:

    def __init__(self):
        self.head = Node(-1)
        self.tail = Node(-1)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, index: int) -> int:

        node = self.head
        for _ in range(index+1):
            node = node.next
            if node == self.tail:
                return -1
        
        return node.val

        

    def addAtHead(self, val: int) -> None:
        new_node = Node(val,prev = self.head, next = self.head.next)
        
        tmp = self.head.next
        self.head.next = new_node
        tmp.prev = new_node

    def addAtTail(self, val: int) -> None:
        new_node = Node(val,prev = self.tail.prev, next = self.tail)
        
        tmp = self.tail.prev
        self.tail.prev=new_node
        tmp.next = new_node

    def addAtIndex(self, index: int, val: int) -> None:
        
        node = self.head
        for i in range(index+1):
            node = node.next
            if node == self.tail:
                break
        
        if i != index:
            return
        
        new_node = Node(val, prev = node.prev, next = node)
        
        tmp = node.prev
        node.prev = new_node
        tmp.next = new_node
        
    def deleteAtIndex(self, index: int) -> None:

        node = self.head
        for _ in range(index+1):
            node = node.next
            if node == self.tail:
                return
        
        prev = node.prev
        prev.next = node.next
        if node.next:
            node.next.prev = prev

        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)