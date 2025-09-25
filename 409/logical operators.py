number = int(input("enter an integer: "))
if (number % 3 == 0) and (number % 5 ==0):
    print(f"The number {number} is divisible by both 3 and 5.")
else:
    print(f"The number {number} is NOT divisible  by both 3 and 5.")