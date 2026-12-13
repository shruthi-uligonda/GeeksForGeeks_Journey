# Missing Characters in Panagram

import string 

class Solution:
    def missingPanagram(self, s):
        # code here
        present_chars = set()
        for ch in s:
            present_chars.add(ch.lower())
        missing = []
        for ch in string.ascii_lowercase:
            if ch not in present_chars:
                missing.append(ch)
        if len(missing) == 0:
            return -1
        return "".join(missing)
