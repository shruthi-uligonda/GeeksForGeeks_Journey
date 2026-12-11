# Range Sum Query

class Solution:
    def querySum(self, arr: list[int], queries: list[list[int]]) -> list[int]:
        # code here
        n = len(arr)
        result = []
        prefix = [0] * n
        prefix[0] = arr[0]
        sum_val = 0 
        for i in range(1, n):
            prefix[i] = prefix[i - 1] + arr[i]
        for left, right in queries:
            right = right - 1
            left = left - 1
            if left - 1 >= 0:
                sum_val = prefix[right] - prefix[left - 1]
            else:
                sum_val = prefix[right]
            result.append(sum_val)
        return result
