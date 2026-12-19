# Minimum in BST

"""
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
"""

class Solution:
    def minValue(self, root):
        # code here
        if root is None:
            return None
        best_val = root.data
        def dfs(node):
            nonlocal best_val
            if node is None:
                return None
            if node.data < best_val:
                best_val = node.data
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return best_val
        
        
        
        
