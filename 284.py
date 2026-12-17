# Stack using Linked List

''' Structure of linked list Node
 class Node:
    def __init__(self, val):
        self.data = val
        self.next = None 
'''

class myStack:

    def __init__(self):
        self.head = None
        self.count = 0
        
    def isEmpty(self):
        return self.head is None

    def push(self, x):
        new_node = Node(x)
        new_node.next = self.head
        self.head = new_node
        self.count += 1

    def pop(self):
        if self.isEmpty():
            return 
        self.head = self.head.next
        self.count -= 1

    def peek(self):
        if self.isEmpty():
            return -1
        return self.head.data

    def size(self):
        return self.count
        
