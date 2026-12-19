# Odd Elements in Binary Tree

class Node:
    def __init__(self, val, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right
        
class solution:
    def odd_element(self, root):
        if root is None:
            return None
        odd_values = root.val
        res = []
        def odd(node):
            if node is None:
                return None
            if node.val % 2 != 0:
                res.append(node.val)
            odd(node.left)
            odd(node.right)
        odd(root)
        return res
        
        
root = Node(1, Node(34), Node(21, Node(44)))
print(solution().odd_element(root))
