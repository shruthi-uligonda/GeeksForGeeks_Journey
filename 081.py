# Adjacent XOR Transformation

class Solution:
    def xorArray(self, arr):
        # code here
        n = len(arr)
        for i in range(n - 1):
            arr[i] = arr[i] ^ arr[i + 1]  # Perform XOR function by converting each integer into binary form
        return arr
