# Replace With XOR of Adjacent

class Solution:
    def replaceElements(self, arr):
        # code here
        n = len(arr)
        prev = arr[0]
        for i in range(n):
            if i == 0:
                arr[i] = arr[i] ^ arr[i + 1]
            elif i == (n - 1):
                arr[i] = prev ^ arr[i]
            else:
                curr = arr[i]
                arr[i] = prev ^ arr[i + 1]
                prev = curr
        return arr
