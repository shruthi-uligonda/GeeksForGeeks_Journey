# Queue Using Array

class myQueue:
    def __init__(self, n):
        self.arr = [0] * n
        self.capacity = n
        self.front = 0
        self.size = 0

    def isEmpty(self):
        return self.size == 0
    
    def isFull(self):
        return self.size == self.capacity

    def enqueue(self, x):
        if self.isFull():
            return 
        rear = (self.front + self.size) % self.capacity
        self.arr[rear] = x
        self.size += 1
    
    def dequeue(self):
        if self.isEmpty():
            return 
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
    
    def getFront(self):
        if self.isEmpty():
            return -1
        return self.arr[self.front]
    
    def getRear(self):
        if self.isEmpty():
            return -1
        rear = (self.front + self.size - 1) % self.capacity
        return self.arr[rear]
