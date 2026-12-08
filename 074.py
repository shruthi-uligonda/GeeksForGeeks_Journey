# Most Frequent of Two

class Solution:
    def moreFrequent(self, arr, x, y):
        #code here
        count1 = count2 = 0
        for i in range(len(arr)):
            if arr[i] == x:
                count1 +=1 
            if arr[i] == y:
                count2 += 1
        if count1 > count2:
            return x
        elif count1 == count2:
            return (x if x < y else y)
        else:
            return y
