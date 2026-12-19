# Sum of Binary Tree

'''
Definition for Node
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None
'''        

class Solution:
    def sumBT(self, root):
        #code here
        res = []
        def dfs(node):
            if node is None:
                return 0
            dfs(node.right)
            res.append(node.data)
            dfs(node.left)
        dfs(root)
        return sum(res)
