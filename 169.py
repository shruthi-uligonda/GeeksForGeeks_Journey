# Check if All Characters Same

class Solution:
    def allCharactersSame (self, s):
        # code here
        set1 = set(s)
        if len(set1) == 1:
            return True
        return False
