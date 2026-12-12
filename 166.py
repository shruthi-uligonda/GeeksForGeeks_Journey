# Alternate Merge Two Strings

class Solution:
    def merge(self, s1, s2):
        # code here
        result = []
        i = j = 0
        while i < len(s1) and j < len(s2):
            result.append(s1[i])
            result.append(s2[j])
            i += 1
            j += 1
        result.append(s1[i:])
        result.append(s2[j:])
        return "".join(result)
