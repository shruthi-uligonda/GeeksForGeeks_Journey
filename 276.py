# Check if Date is Valid

import datetime
d = int(input())
m = int(input())
y = int(input())

# code here
if 1800 <= y <= 9999:
    try:
        datetime.date(y,m,d)
        print("true")
    except ValueError:
        print("false")
else:
    print("false")
