# Left View of Binary Tree

''' Structure of Binary Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None 
'''

class Solution:
    def leftView(self, root):
        # code here
        self.elements = []
        self.left_view(root, 0)
        return self.elements
        
    def left_view(self, root, level):
        if root is None:
            return  
        
        if len(self.elements) == level:
            self.elements.append(root.data)
        
        self.left_view(root.left, level + 1)
        self.left_view(root.right, level + 1)
        
        
