# Binary Tree Having Exactly One Child

class Node:
    def __init__(self, val, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right
        
class solution:
    def one_child(self, root):
        if root is None:
            return 0
        if root.left is None and root.right is not None:
            return 1 + self.one_child(root.right)
        elif root.right is None and root.left is not None:
            return 1 + self.one_child(root.left)
        return self.one_child(root.left) + self.one_child(root.right)
        
root = Node(10, Node(20, None, Node(30, Node(40), None)), Node(50))
print(solution().one_child(root))
    
