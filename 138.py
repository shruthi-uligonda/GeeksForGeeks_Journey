# Union of Two Sorted with Distinct

class Solution:
    def findUnion(self,a,b):
        # code here 
        s1 = set(a)
        s2 = set(b)
        s1.update(s2)
        return sorted(s1)
