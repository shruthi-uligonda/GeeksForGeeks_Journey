# Keypad Typing

class Solution:
    def printNumber(self, s):
        # code here
        dic = {2:"abc", 3:"def",4:"ghi", 5: "jkl",
        6: "mno", 7:"pqrs", 8:"tuv", 9: "wxyz"}
        result = ""
        for ch in s:
            for key, value in dic.items():
                if ch in value:
                    result += str(key)
        return result
