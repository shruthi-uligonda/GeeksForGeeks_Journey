# Longest Substring with All 1's

class Solution:
    def longestSubstring(self, s: str) -> int:
        # code here
        left = max_len = 0 
        for right in range(len(s)):
            if s[right] == "1":
                max_len = max(max_len, right - left + 1)
            else:
                left = right + 1
        return max_len
            
