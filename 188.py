# Length of the Last Word

class Solution:
    def lastWordLen(self, s):
        # code here
        spliting = s.split()
        return len(spliting[-1])
