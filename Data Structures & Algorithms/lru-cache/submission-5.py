from collections import OrderedDict
class LRUCache:

    def __init__(self, capacity: int):
        self.mp = OrderedDict()
        self.capacity = capacity
        

    def get(self, key: int) -> int:
        if key not in self.mp:
            return -1
        
        # the key was accessed move to the end 
        self.mp.move_to_end(key)

        # return the value
        return self.mp[key]
        

    def put(self, key: int, value: int) -> None:
        
        # put/update the key
        self.mp[key] = value

        # move the key to the end
        self.mp.move_to_end(key)

        # if capacity exceeds pop the first item
        if len(self.mp) > self.capacity:
            self.mp.popitem(last=False)

        
