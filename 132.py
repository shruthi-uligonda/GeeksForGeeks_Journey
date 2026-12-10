# Element with Non-Multiple Frequency

class Solution:
    def uniqueElement(self, arr: list[int], k: int) -> int:
        # code here
        freq = {}
        for i in arr:
            if i not in freq:
                freq[i] = 1
            else:
                freq[i] += 1
        for key, count in freq.items():
            if count % k != 0:
                return key
