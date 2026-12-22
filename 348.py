# Degree For Each Vertex

class Solution:
    def findInOutDegree(self, V: int, edges: list[list[int]]) -> list[list[int]]:
        # code here
        in_degree = [0] * V
        out_degree = [0] * V
        
        for u, v in edges:
            out_degree[u] += 1
            in_degree[v] += 1
        return [[in_degree[i], out_degree[i]] for i in range(V)]
