#1.integer array
import array
nums = array.array('i',[1,2,3,4,5])
print(nums[0])
print(nums[-1])

#2.elements from index
nums= array.array('i',[1,2,3,4,5])
print(nums[2:5])

#3.slice in negative
nums = array.array('i',[-1,-2,-3,-4,-5])
print(nums[-1:-5])

#4.
nums = array.array('i',[1,2,3,4,5])
print(nums[::2])

#5.reverse
nums =array.array('i',[5,10,15,20,25,30])
print(nums[:4])
sum = 0
for x in nums:
    sum+=0
print('total sum:',x)
print('sum:',sum)

#6.
nums = array.array('i',[1,2,3,4,5])
print(nums[::-1])

