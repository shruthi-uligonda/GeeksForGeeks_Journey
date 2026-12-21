# BFS of Graph

class Solution:
    def bfs(self, adj: list[list[int]]) -> list[int]:
        # code here
        visited = {0}
        q = deque([0])
        result = []
        
        while q:
            node = q.popleft()
            result.append(node)
            for nxt in adj[node]:
                if nxt not in visited:
                    visited.add(nxt)
                    q.append(nxt)
        return result
