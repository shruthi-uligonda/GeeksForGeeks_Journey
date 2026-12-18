# Diameter of Binary Tree

''' Structure of binary tree Node 
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def diameter(self, root):
        # code here
        self.diameter = 0
        
        def height(root):
            if not root:
                return 0
            left = height(root.left)
            right = height(root.right)
            self.diameter = max(self.diameter, left + right)
            return 1 + max(left, right)
        height(root)
        return self.diameter
        
