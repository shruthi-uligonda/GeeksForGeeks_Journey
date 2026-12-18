# Queue using Stack

class myQueue:

    def __init__(self):
        self.in_stack = []
        self.out_stack = []
        
    def _shift_stacks(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
                
    def enqueue(self, x):
        self.in_stack.append(x)
        
    def dequeue(self):
        self._shift_stacks()
        if self.out_stack:
            self.out_stack.pop()

    def front(self):
        self._shift_stacks()
        if not self.out_stack:
            return -1
        return self.out_stack[-1]


    def size(self):
        return len(self.in_stack) + len(self.out_stack)
