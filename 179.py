# Sort String in Descending Order

class Solution:
    def reverseSort(self, s): 
        # code here
        result = ""
        new_s = sorted(s)
        result = "".join(new_s[::-1])
        return result
