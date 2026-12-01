class DLL:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None



class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}
        self.left, self.right = DLL(0, 0), DLL(0, 0)
        self.left.next = self.right
        self.right.prev = self.left # most recent

    def insert(self, node):
        temp = self.right.prev
        self.right.prev = node
        node.next = self.right
        node.prev = temp
        temp.next = node

    def remove(self, node):
        node.next.prev = node.prev
        node.prev.next = node.next
        node.next, node.prev = None, None


    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.remove(self.cache[key])
        self.insert(self.cache[key])
        return self.cache[key].val


        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].val = value
            self.remove(self.cache[key])
            self.insert(self.cache[key])
        else:
            node = DLL(key, value)
            self.cache[key] = node
            if len(self.cache) > self.cap:
                print(self.cache[self.right.prev.key].val)
                del self.cache[self.left.next.key]
                self.remove(self.left.next)
                
            self.insert(node)
        
