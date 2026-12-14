fruits={'oranges','mangoes','banana','grapes','pineapple','guava'}
print(fruits)
print(type(fruits))
#membership operartor to chech if something exist
print('oranges' in fruits)
#.add
fruits.add('lemon')
print(fruits)
#update
fruits.update(['cherry','grapes'])
print(fruits)
#.remove
fruits.remove('oranges')
print(fruits)
#days = {"monday","tuesday","wednesday","thursday", 
#"friday","saturday","sunday","sunday","sunday","sunday"}
#print(days)
#1. Remove friday and sunday from the set using methods.
#2. Add them back to the set
#Task: Tuples and Set
days = {"monday","tuesday","wednesday","thursday", 
"friday","saturday","sunday","sunday","sunday","sunday"}
print(days)
#remove
days.remove('friday')
print(days)
days.remove('sunday')
print(days)
#update
days.update(['friday','sunday'])
print(days)