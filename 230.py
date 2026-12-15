# Size of Doubly Linked List

'''class Node:

    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None '''
class Solution:
    def findSize(self, head):
       #Code Here
        count = 0
        temp = head
        while temp:
            temp = temp.next
            count += 1
        return count
