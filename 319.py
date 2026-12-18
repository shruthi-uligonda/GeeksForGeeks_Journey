# Right View of Binary Tree

'''
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def rightView(self, root):
        # code here
        self.elements = []
        self.right_view(root, 0)
        
        return self.elements
        
    def right_view(self, root, level):
        if root is None:
            return
        if len(self.elements) == level:
            self.elements.append(root.data)
            
        self.right_view(root.right, level + 1)
        self.right_view(root.left, level + 1)
