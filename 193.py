# Remove Sandwiched Vowels

class Solution:
    def sandwichedVowel(self, s):
        # code here
        n = len(s)
        if n <= 2:
            return s
        vowels = {'a', 'e', 'i', 'o', 'u'}
        result = [s[0]]
        for i in range(1, n - 1):
            if s[i] in vowels and s[i - 1] not in vowels and s[i + 1] not in vowels:
                continue
            result.append(s[i])
        result.append(s[-1])
        return "".join(result)
