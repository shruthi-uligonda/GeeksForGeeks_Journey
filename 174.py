# String with Number at End

class Solution:
	def isSame(self, s):
		# code here
		i = len(s) - 1
		while i >= 0 and s[i].isdigit():
		    i -= 1
		last_number = int(s[i + 1 :])
		length = len(s[:i + 1])
		if last_number == length:
		    return 1
		else:
		    return 0
