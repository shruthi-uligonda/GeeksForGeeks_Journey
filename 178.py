# Remove All Except Alphabets

class Solution:
    def removeChars(self, s: str) -> str:
        # code here
        result = []
        for ch in s:
            if ch.isalpha():
                result.append(ch)
        return "".join(result)
