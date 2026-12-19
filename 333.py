# Sum of Leaf Nodes

'''
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None
'''        

class Solution:
    def leafSum(self, root):
        
        if root is None:
            return 0
        
        if root.left is None and root.right is None:
            return root.data
            
        return self.leafSum(root.left) + self.leafSum(root.right)
