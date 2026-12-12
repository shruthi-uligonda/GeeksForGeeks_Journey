# Remove Common and Concat

class Solution:
    def concatenatedString(self,s1,s2):
        #code here
        set1 = set(s1)
        set2 = set(s2)
        res1 = [ch for ch in s1 if ch not in set2]
        res2 = [ch for ch in s2 if ch not in set1]
        result = "".join(res1) + "".join(res2)
        return result if result else -1
