# ==>[1] adion susbs mult div
a=int(input("enter a number"))
b=int(input("enter another number"))

print("aadition is =",a+b)
print("substraction is =",a-b)
print("multiplication is =",a*b)
print("division is =", a/b)

# ==>[2] qoutient and remainder
a=int(input("enter a number"))
b=int(input("enter a anothe number"))

print("the remainder is =",a%b)
print("the qoutient will be=", a/b)

# # ==>[3] divisible by 3 and 5
a= int(input("enter a number"))

if a%3==0 and a%5==0:
    print("entered number is divisible by 3 and 5")
else:
    print("entered number is not divisible by 3 and 5")

# # ==> [4] square and cube 
a=int(input("enter a number"))

print(f"square of that number is = {a*a} and cube of that number is = {a*a*a}")

# # ==> [5] increment and decrement by 1

a=1
while a<=20:
    print(a)
    a+=1
    
b=20
while b>=1:
    print(b)
    b-=1

# # ==> [5] increment and decrement by 1

a=int(input("enter a integer"))
while a<=50:
    print(a)
    a+=1
    
b=int(input("enter another integer"))
while b>=1:
    print(b)
    b-=1

# # ==> [6] divisible by 4 and 5 
a=int(input("enter a integer"))
if a%4==0 and a%5==0 :
    print("given integer is divisible by 4 and 5")
else:
    print("given integer is not divisible by 4 and 5")

# # ==>[7] weight division

a=float(input("enter your weight in kgs"))
if a<50:
    print("you are under weighted")
elif a>50 and a<80:
    print("you are normal weighted")
else:
    print("you are over weighted")

# # multiple of 3and5
a=int(input("enter a integer"))
if a%3==0 and a%5==0:
    print("given number is multiple of 3 and 5")
else:
    print("the given number is not multiple of 3 and 5 ")

# #==[10] prime numbers b\w 0-50
print("the even numbers are:")
for a in range(0,50):
    if a%2==0:
        print(a)

# # prime number concept 
a=int(input("enter a number"))
count=0
for i in range(1,a+1):
    if a%i==0:
        count+=1
        
if count==2:
    print("it is prime")
else :
    print("it is not")