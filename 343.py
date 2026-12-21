# Adjacency List to Matrix

class Solution: 
    def adjToMat(self, adj):
        # code here
        n = len(adj)
        mat = [[0] * n for _ in range(n)]
        
        for i in range(n):
            for v in adj[i]:
                mat[i][v] = 1
        return mat
