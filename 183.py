# Divisibility by 4 Check

class Solution:
	def divisibleBy4 (self, s):
		# code here
		return int(s[-2:]) % 4 == 0
