# Insert in Sorted List

'''Definition of a Linked List Node
class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
'''

class Solution:
    def sortedInsert(self, head, key):
        # code here
        nn = Node(key)
        if head is None:
            nn = Node(key)
        temp = head
        while temp:
            if key < temp.data and temp is head:
                nn.next = head
                head = nn
                break
            if temp.next is None or key <= temp.next.data:
                nn.next = temp.next
                temp.next = nn
                break
            temp = temp.next
        return head
