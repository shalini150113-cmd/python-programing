#LOOPS: 
for i in range(1,9):
    print(i)
    print("done")
count=0
while count>=10:
    print(count)
    count+=count
# part 1: Conditonal statements (making decsions)

conditional statements allow your program to execute different code blocks based
on weather certain conditons are true or false.

1. the IF ststements 
-------------
The IF stetement is the simplest from of descion-making. It
exceute a block of code only If a specified is true.

Syntax:
if condition:
    # Code to execute if condition is true

Example: checking a grade 
score = 95
if score > 90:
    print("excellent! You've earned an A.")

2. The IF-ELSE Statement 
-------------------------------
This ststement provides an alternative path for when 
the IF conition is false. It's a classic "this or that" descision

Synatx: if condion:
      #Code to execute if condition is TRUE 
else:
     # Code to executre if condition is FALSE

Example : Checking if a number is even or odd
num=17
if num % 2 == 0:
    print(f"{num} id an even number .")
else:
    print(f"{num} id an odd number .")

    3. The IF-ELIF-ELSE Statement (Chained Conditionals)
----------------------------------------------------------------
Used when you have more than two possible outcomes. It checks conditionals
in order and executes the block for the FIRST one that is true.The final ELSE is 
optional and runs if none of the preceding conditions were met. 

Syntax:
  #Block 1 
elif condition _2:
# Block 2
elif condition_3:
  # Block 3

Example: Asing grades based on score 
score = 78
if dcire >= 90:
    grade = "A"
elif score>= 80:
    grade =- "B"
elif  score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

4. Nested TF-else STETEMENTS 
----------------------------------------
You can control flow stsements inside other ones. This is called nesting .

Example: Ticket printing for a park 
age = 10 
day = "Weekend"

if age < 18:
    # Logical for child 
    if day == "Weekend"
    price = 15 
  else : # Weekday 
      price = 10
else :
# logical for an adult 
if day == "Weekend":
    price = 25
else: # Weekday 
    price = 20 
     

print(f"The ticket price is ${price}.")

Note: While powerful, deeply nested IF ststements can become hard 
to read. Often, a chained TF-ELIF-ELSE can simplify thr logic.




.
