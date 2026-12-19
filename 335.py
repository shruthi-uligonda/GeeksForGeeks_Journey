# Sum of Right Leaf Nodes

'''
# Tree Node
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None
        
'''
class Solution:
    def rightLeafSum(self,root):
        # code here
        if root is None:
            return 0
        total = 0
        if root.right is not None:
            if root.right.left is None and root.right.right is None:
                total += root.right.data
            else:
                total += self.rightLeafSum(root.right)
        total += self.rightLeafSum(root.left)
        return total

