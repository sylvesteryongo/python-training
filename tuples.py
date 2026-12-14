fruits=('Apple','Pineapple','Guave','Grape','Banana')
print(fruits)
print(type(fruits))
print(fruits[3])
#slicing a tuple
print(fruits[1:5])

#convert tuple into a list[] function inorder to mutate 
fruits=list(fruits)
print(fruits)
print(type(fruits))
#modify or mutate
fruits[4]='Lemon'
print(fruits)
#Convert back to tuple using tuple () function
fruits=(tuple(fruits))
print(fruits)
print(type(fruits))
#add watermelon at the end
('Apple', 'Pineapple', 'Guave', 'Grape', 'Lemon')
fruits=(list(fruits))
print(fruits)
print(type(fruits))
fruits.append('Watermelon')
print(fruits)
#Convert to Tuple
Fruits=(tuple(fruits))
print(fruits)
print(type(fruits))
