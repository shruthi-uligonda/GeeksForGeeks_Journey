# Preorder Traversal

'''Structure of Tree Node
class Node:
    def __init__(self,val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def preOrder(self, root):
        res = []
        def dfs(node):
            if node is None:
                return
            res.append(node.data)
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return res
