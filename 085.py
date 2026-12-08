# Max and Min Product from 2 Arrays

class Solution:
    
    def minMaxProduct(self, arr1, arr2):
        # code here
        max_val = arr1[0]
        min_val = arr2[0]
        for i in range(len(arr1)):
            if arr1[i] > max_val:
                max_val = arr1[i]
        for j in range(len(arr2)):
            if arr2[j] < min_val:
                min_val = arr2[j]
        return (max_val * min_val)
