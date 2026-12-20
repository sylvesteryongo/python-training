#create a new file tuples_task.py
# numbers = (10, 20, 30, 40, 50)Add 60 to the end,Replace 30 with 35.
#values = (15, 5, 30, 25, 10) arrange the elements in ascending order.
#fruits = ("apple", "banana", "cherry", "banana", "mango", "banana")
#Count occurrences of #"banana",Remove all occurrences of "banana".
#names = ("Alice", "Bob", "Charlie", "David") Reverse the order of elements using 
#sort method.
#colors = ("red", "blue", "green")add "yellow" at index 1,Extend with ["purple", 
#"orange"]

#add 60 to the end ,replace 30 with 35
numbers = (10, 20, 30, 40, 50)
print(type(numbers))
numbers=(list(numbers))
print(numbers)
print(type(numbers))
numbers.append(60)
print(numbers)
numbers[2]=(35)
print(numbers)
#arrange the value using ascending order
#convert to list ()
values = (15, 5, 30, 25, 10)
print(type(values))
values=(list(values))
print(values)
print(type(values))
values.sort
print(values)

#fruits = ("apple", "banana", "cherry", "banana", "mango", "banana")
#Count occurrences of #"banana",Remove all occurrences of "banana".

fruits = ("apple", "banana", "cherry", "banana", "mango", "banana")
count = fruits.count("banana")
print("Number of bananas:", count)
print(type(fruits))
fruits=(list(fruits))
print(fruits)
print(type(fruits))

fruits.remove('banana')
print(fruits)
fruits.remove('banana')
print(fruits)
fruits.remove('banana')
print(fruits)

#names = ("Alice", "Bob", "Charlie", "David") Reverse the order of elements using sort method.

names = ("Alice", "Bob", "Charlie", "David")
print(type(names))
names=(list(names))
print(names)
print(type(names))
names.sort(reverse=True)
print(names)

#colors = ("red", "blue", "green")add "yellow" at index 1,Extend with ["purple","orange"]
colors = ("red", "blue", "green")
print(type(colors))
colors=(list(colors))
print(colors)
print(type(colors))
#add yellow at index 1
colors.insert(1,'yellow')
print(colors)
colors=['red', 'yellow', 'blue', 'green']
#Extend with ["purple","orange"]
colors.extend(['purple','orange'])
print(colors)
colors.extend(['pink'])
print(colors)