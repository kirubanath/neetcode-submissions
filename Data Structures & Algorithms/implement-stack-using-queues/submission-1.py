"""
Que is first in first out
Stack is last in first out
So we just reverse the order during insertion!
"""
class MyStack:

    def __init__(self):
        self.q = deque()
        

    def push(self, x: int) -> None:
        # Rather then append at the end append and push it to the front

        self.q.append(x)

        # take from the front and put it in the back:
        for _ in range(len(self.q)-1):
            elem = self.q.popleft()
            self.q.append(elem)
        

    def pop(self) -> int:
        return self.q.popleft()

    def top(self) -> int:
        return self.q[0]
        

    def empty(self) -> bool:
        return len(self.q) == 0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()