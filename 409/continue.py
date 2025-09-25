#continue

nums = [1,-5,-6,-8,-9,4,5,2,0]
for num in nums:
    if num <0:
        continue
    print(num)

#skip multiples of 3
for i in range(1,12):
    if i % 3 == 0:
        continue
    print (i)


#pass
for number in range (1,9):
    if number==7:
        pass
        print("number:", number)








