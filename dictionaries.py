person={'name':'john',
        'id':2673647,
        'age':32,
        'city':'kisumu'

}
print(person)
print(type(person))
#we use key to display values
print(person['name'])
print(person['age'])
#add
person['state']='kenya'
print(person)
#update
person['age']=40
print(person)
#add occupation
person['occupation']='footballer'
print(person)
#update name
person['name']='kyle'
print(person)