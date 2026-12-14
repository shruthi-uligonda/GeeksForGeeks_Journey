# Max Sum Using Recursion

'''def max_val(arr, n):
    if n == 1:
        return arr[0]
    return max(arr[n - 1], max_val(arr, n - 1))

arr = [23, 41, 12, 1, 34]
print(max_val(arr, len(arr)))'''


def greater(i, arr, m):
    if i == 0:
        return arr[0]
    m = max(m, arr[i])
    return max(m, greater(i - 1, arr, m))
    
arr = [87, 65, 45, 71]
m = float('-inf')
print(greater(len(arr) - 1, arr, m)
