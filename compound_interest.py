"""compound interest rate
amount = principal * ( 1 + rate / 100 ) ** time
"""

principal = float(input("enter principal amount :"))
rate = float(input("enter rate of interest :"))
time = float(input("enter time :"))

amount = principal * ( 1+rate/100 ) **time
print(amount)
ci = amount - principal
print("compound interest is :",ci)