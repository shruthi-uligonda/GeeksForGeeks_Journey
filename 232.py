# Kth from End of Linked List

""" Structure of Linked List Node
class Node:
    def __init__(self, x):
        self.data = x
        self.next = None
"""

class Solution:
    def getKthFromLast(self, head, k):
        # code here
        count = 0
        temp = head
        while temp:
            temp = temp.next
            count += 1
        if k > count:
            return -1
        temp = head
        value = count - k 
        while value > 0:
            temp = temp.next
            value -= 1
        return temp.data
            
        
