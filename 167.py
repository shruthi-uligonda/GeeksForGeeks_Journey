# Delete Alternate Characters

class Solution:
    def delAlternate (self, s):
        # code here 
        string = s[0]
        for i in range(2, len(s), 2):
            string += s[i]
        return string
