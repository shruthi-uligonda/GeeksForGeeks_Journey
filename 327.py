# Binary Numbers using Recursion

def binary_num(num, curr = ""):
    if len(curr) == num:
        print(curr)
        return 
    binary_num(num, curr + "0")
    binary_num(num, curr + "1")
binary_num(3)
