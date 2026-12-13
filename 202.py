# Count Distinct Vowels in String

class Solution:
    def countVowels(self, s):
        #code here
        vowels = {'a', 'e', 'i', 'o', 'u'}
        distinct_found = {ch for ch in s if ch in vowels}
        return len(distinct_found)
