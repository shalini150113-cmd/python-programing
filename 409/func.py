# 4. write a function largest_of_three(a,b,c)
n1=int(input("enter first number"))
n2=int(input("enter second number"))
n3=int(input("enter third number"))
def largest_of_three(a,b,c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
largest = largest_of_three(3,6,9)
print(largest)

#5. reverse_string(s)
def func_str(str):
    str = "durga"
    print(str[::-1])
func_str(str)

# 6.vowels
s = input("enter the name")
def count_vowels(s):
    vowels ="AEIOUaeiou"
    count = 0
    for char in s:
        if char in vowels:
            count
        return count
print(count_vowels(s))







