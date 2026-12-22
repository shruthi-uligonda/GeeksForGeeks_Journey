# Directed Graph Cycle

from collections import deque

class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        V = len(adj)
        indegree = [0] * V
        
        for i in range(V):
            for neighbour in adj[i]:
                indegree[neighbour] += 1
        
        q = deque()
        
        for i in range(V):
            if indegree[i] == 0:
                q.append(i)
        count = 0
        
        while q:
            node = q.popleft()
            count += 1
            
            for neighbour in adj[node]:
                indegree[neighbour] -= 1
                
                if indegree[neighbour] == 0:
                    q.append(neighbour)
                    
        return count != V
