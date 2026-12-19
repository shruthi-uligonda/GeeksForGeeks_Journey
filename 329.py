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






'''class Node:
    def __init__(self, val, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right
        
class solution:
    def max_val(self, root):
        if root is None:
            return None
            
        best_val = root.val
        
        def dfs(node):
            nonlocal best_val
            if node is None:
                return
            
            if node.val > best_val:
                best_val = node.val
                
            dfs(node.left)
            dfs(node.right)
            
        dfs(root)
        return best_val
        
root = Node(1, Node(82), Node(31, Node(44)))
print(solution().max_val(root))'''
