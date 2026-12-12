# Remove Vowels

class Solution:
    def removeVowels(self, s):
        # code here
        vowels = "aeiouAEIOU"
        return "".join(ch for ch in s if ch not in vowels)
