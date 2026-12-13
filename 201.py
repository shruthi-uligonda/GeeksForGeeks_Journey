# Same Frequency in Two Halves

class Solution:
    def halvesMatch(self, s):
        # code here
        n = len(s)
        half = n // 2
        left = s[:half]
        right = s[half + 1 :] if n % 2 == 1 else s[half:]
        freq_left = {}
        freq_right = {}
        for ch in left:
            freq_left[ch] = freq_left.get(ch, 0) + 1
        for ch in right:
            freq_right[ch] = freq_right.get(ch, 0) + 1
        return freq_left == freq_right
