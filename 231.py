# Doubly Linked List Traversal

''' Structure of doubly linked list Node
  class Node:
      def __init__(self, x):
          self.data = x
          self.next = None
          self.prev = None
'''
class Solution:
    def displayList(self, head):
        # code here
        res1 = []
        res2 = []
        temp = head
        tail = None
        while temp:
            res1.append(temp.data)
            tail = temp
            temp = temp.next
        curr = tail
        while curr:
            res2.append(curr.data)
            curr = curr.prev
        return [res1, res2]
        
        
        
        
        
        
