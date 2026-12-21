# Adjacency Matrix to List

class Solution:
    def matToAdj(self, mat):
        # code here
        n = len(mat)
        adj = [[] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if mat[i][j] == 1:
                    adj[i].append(j)
        return adj
