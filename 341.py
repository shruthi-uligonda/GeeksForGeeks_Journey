# Direct Edge Between Two Vertices

class Solution:
    def checkEdge(self, adj, u, v):
    # code here
        return v in adj[u]
