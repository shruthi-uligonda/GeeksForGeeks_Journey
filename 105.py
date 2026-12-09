# Minimum Time with Alternating Techniques

class Solution:

    def minTime(self, a, b):
        """ code here """
        count_even_a = count_odd_a = 0
        count_even_b = count_odd_b = 0
        for i in range(len(a)):
            if i % 2 == 0:
                count_even_a += a[i]
            else:
                count_odd_a += a[i]
        for j in range(len(b)):
            if j % 2 == 0:
                count_even_b += b[j]
            else:
                count_odd_b += b[j]
        return min(count_even_a + count_odd_b, count_odd_a + count_even_b)
