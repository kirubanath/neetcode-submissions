class Pair:
    def __init__(self,key,val):
        self.key = key
        self.val = val

class HashTable:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.mp   = [None]*self.capacity

    def insert(self, key: int, value: int) -> None:
        
        # check if the key is already present
        index = self.hash(key)

        while True:
            if self.mp[index] == None:
                break
            
            if self.mp[index].key == key:
                self.mp[index].val = value
                return 
            index+=1
            index = index%self.capacity

        # first check if the size is half the capacity: 
        insert_index = self.hash(key)

        while True:
            if self.mp[insert_index] == None:
                break
            
            insert_index+=1
            insert_index = insert_index%self.capacity
        
        self.mp[insert_index] = Pair(key,value)

        self.size+=1

        # resize if capacity reached:
        if 2*(self.size) >= self.capacity:
            self.resize()



    def get(self, key: int) -> int:

        # get the index
        index = self.hash(key)

        while True:

            # Empty at the location
            if self.mp[index] == None:
                return -1 
            
            # Found the key
            if self.mp[index].key == key:
                return self.mp[index].val

            # check the next available index
            index+=1
            index = index%self.capacity # to prevent overflow


    def remove(self, key: int) -> bool:

        # Find the location
        index = self.hash(key)

        while True:
            
            # if the location is empty:
            if self.mp[index] == None:
                return False
            
            # if we found the key:
            if self.mp[index].key == key:
                self.mp[index] = None
                self.size-=1
                
                # ! Very important: 
                # Now that we are removing the key we need to reinset the chain!
                while True:
                    index = index+1
                    index = index%self.capacity
                    
                    if self.mp[index] == None:
                        #we finished everything 
                        return True
                    
                    pair = self.mp[index]
                    self.mp[index] = None
                    self.size -=1
                    self.insert(pair.key,pair.val)
            
            index +=1
            index = index%self.capacity


    def getSize(self) -> int:
        return self.size


    def getCapacity(self) -> int:
        return self.capacity
    
    def hash(self,key):
        # count = 0
        # for c in key:
        #     count+=ord(c)
        
        # return count%self.capacity
        return key%self.capacity


    def resize(self) -> None:

        # old map which we need to expand
        old_mp = self.mp
        
        # double the capacity
        self.capacity = 2*self.capacity

        # reset size to 0 (since insert will get it back)
        self.size = 0

        # Initialize new map
        self.mp = [None]*self.capacity

        # Insert all the old elements:
        for pair in old_mp:
            if pair != None:
                self.insert(pair.key,pair.val)



