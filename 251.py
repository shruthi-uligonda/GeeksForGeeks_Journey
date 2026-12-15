# Automorphic Number

class Solution:
    def isAutomorphic(self, n: int) -> str:
        # code here
        square = n * n 
        return "true" if str(square).endswith(str(n)) else "false"
