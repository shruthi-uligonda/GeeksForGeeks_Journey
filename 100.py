# Max Product K Sized Subarray

class Solution:
    def findMaxProduct(self, arr, k):
        #code here
        left = right = 0
        product = new_product = 1
        while right < len(arr):
            new_product *= arr[right]
            if right - left + 1 == k:
                product = max(product, new_product)
                new_product //= arr[left]
                left += 1
            right += 1
        return product
