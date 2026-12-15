# Intersection Sorted Linked Lists

'''Structure of a Linked list Node
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

'''
class Solution:
    def findIntersection(self,head1,head2):
        # code here
        temp1 = head1
        temp2 = head2
        ans_head = None
        ans_tail = None
        while temp1 and temp2:
            if temp1.data == temp2.data:
                new_node = Node(temp1.data)
                if ans_head is None:
                    ans_head = new_node
                    ans_tail = new_node
                else:
                    ans_tail.next = new_node
                    ans_tail = new_node
                temp1 = temp1.next
                temp2 = temp2.next
            elif temp1.data < temp2.data:
                temp1 = temp1.next
            else:
                temp2 = temp2.next
            
        return ans_head
