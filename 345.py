# DFS of Graph

class Solution:
    def dfs(self, adj: list[list[int]]) -> list[int]:
        # code here
        visited = set()
        result = []
        
        def go(node):
            visited.add(node)
            result.append(node)
            for nxt in adj[node]:
                if nxt not in visited:
                    go(nxt)
                    
        go(0)
        return result
