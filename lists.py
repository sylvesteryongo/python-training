fruits=['Banana','Mango','oranges','Grapes','Pineapple']

print(fruits)
#Ordered
print(fruits[2])
#slicing slicing[start index:end index+1]

print(fruits[1:5])
print(type(fruits))

print(fruits[3])
print(fruits[1:4])
print(fruits[1:3])
print(fruits[2:5])

fruits[3]="watermelon"
print(fruits)

print(len(fruits))

print("mango" in fruits)
print("Mango" in fruits)

numbers=[10,20,30,40,50]
numbers.append(60)
numbers.insert(2,55)
#numbers.pop(3)
#numbers.remove(30)

my_list=["alex","Mike",[10,20,["Apple","Mango",['Jane','Mary']],30],True,False]
print(my_list)
print(my_list[4])
print(my_list[2])
print(my_list[2][0])
print(my_list[2][2])
print(my_list[2][2][1])
print(my_list[2][3])
print(my_list[2])
print(my_list[2][2][1])
print(my_list[2][2][2][1])
print(my_list[2][2][2][0])
print(my_list[2][2][2][1])

x=[1,2,3,4,5,6,7,]
y=['a','b','c','d']
#x.extend(y)
#print(x)
#x.reverse()
#print(x)
#y.reverse()
#print(y)
#x.append(56)
#print(x)
x.insert(5,9)
print(x)
