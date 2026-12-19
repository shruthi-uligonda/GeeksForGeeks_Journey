# Sum of Left Leaf Nodes


'''
# Node Class:
class Node:
    def _init_(self,val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def leftLeavesSum(self, root):
        # code here
        if root is None:
            return 0
        total = 0
        if root.left is not None:
            if root.left.left is None and root.left.right is None:
                total += root.left.data
            else:
                total += self.leftLeavesSum(root.left)
                
        total += self.leftLeavesSum(root.right)
        return total
