# Remove Repeated Digits

class Solution:
    def modify(self, N):
        #code here
        new_list = list(str(N))
        result = []
        for i in range(len(new_list) - 1):
            if new_list[i] != new_list[i + 1]:
                result.append(new_list[i])
            else:
                continue
        result.append(new_list[-1])
        return "".join(result)
