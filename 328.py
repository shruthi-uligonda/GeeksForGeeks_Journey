# Power Set

class Solution:
    def powerSet(self, s):
       #code here
        result = []
       
        def backtrack(index, current):
            if index == len(s):
                result.append("".join(current))
                return 
            current.append(s[index])
            backtrack(index + 1, current)
            current.pop()
            backtrack(index + 1, current)
        backtrack(0, [])
        return result
