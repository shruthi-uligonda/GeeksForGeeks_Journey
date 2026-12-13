# Snake Case

class Solution:
    def snakeCase(self, s: str) -> str:
        # code here
        result = []
        for ch in s:
            if ch.isupper():
                result.append(ch.lower())
            elif ch == " ":
                result.append("_")
            else:
                result.append(ch)
        return "".join(result)
