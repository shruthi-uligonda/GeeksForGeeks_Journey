# Linked List Delete at Position

''' Structure of a Linked List node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
'''

class Solution:
    def deleteNode(self, head, x):
        # code here
        if head is None:
            return None
        if x == 1:
            return head.next
        temp = head
        count = 0
        while temp:
            temp = temp.next
            count += 1
        temp = head
        prev = None
        i = 1 
        while i < x and temp is not None:
            prev = temp
            temp = temp.next
            i += 1
        if temp is not None:
            prev.next = temp.next
        return head
