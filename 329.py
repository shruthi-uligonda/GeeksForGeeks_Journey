# Max Val in Binary Tree

class Node:
    def __init__(self, val, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right
        
class solution:
    def max_val(self, root):
        res = []
        def dfs(node):
            if node is None:
                return 
            dfs(node.left)
            res.append(node.val)
            dfs(node.right)
        dfs(root)
        return max(res)
        
root = Node(1, Node(82), Node(31, Node(44)))
print(solution().max_val(root))
