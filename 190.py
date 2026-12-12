# Segregate Different Types of Characters

class Solution:
    def splitString(self, s): 
        # code here 
        alpha = []
        digit = []
        special = []
        for ch in s:
            if ch.isalpha():
                alpha.append(ch)
            elif ch.isnumeric():
                digit.append(ch)
            else:
                special.append(ch)
        s1 = "".join(alpha)if alpha else -1
        s2 = "".join(digit)if digit else -1
        s3 = "".join(special) if special else -1
        return [s1, s2, s3]
