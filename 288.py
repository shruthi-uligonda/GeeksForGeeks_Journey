# Delete Mid of Stack

class Solution:
    def deleteMid(self, s):
        # code here
        n = len(s)
        mid = (n + 1) // 2
        
        def remove_mid(curr_from_bottom):
            if not s:
                return 
            top = s.pop()
            remove_mid(curr_from_bottom - 1)
            if curr_from_bottom != mid:
                s.append(top)
        remove_mid(n)
        return s
