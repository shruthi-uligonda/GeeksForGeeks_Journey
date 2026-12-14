# Check Array is Sorted using Recursion

def check_sort(arr, n = 0):
    if n >= len(arr) - 1:
        return True
    if arr[n] > arr[n + 1]:
        return False
    return check_sort(arr, n + 1)
arr = [2,6,10]
print(check_sort(arr))
