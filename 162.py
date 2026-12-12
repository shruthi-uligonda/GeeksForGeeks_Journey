# Check Palindrome Ignoring Case

class Solution:
    def isPalindrome(self, s: str) -> bool:
        # code here
        s = s.lower()
        return s == s[::-1]
