# Compare two Large Numbers

class Solution:
    def check(self, a, b):
        # code here
        a_clean = a.lstrip("0") or "0"
        b_clean = b.lstrip("0") or "0"
        
        if len(a_clean) < len(b_clean):
            return 1
        if len(a_clean) > len(b_clean):
            return 2
        if a_clean < b_clean:
            return 1
        if a_clean > b_clean:
            return 2
        return 3
