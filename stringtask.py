text1="  python programming  "

print(text1.upper())

text2=text1.strip()

name= " JOHn o"

print(name.lower())
print(name.strip())

sentence_one = "The Dog Breed is German Shepherd"

print(sentence_one[8:23])

sentence_two = "Defeats for the Clinton forces, this was her moment of triumph"

print(sentence_two[16:30 ])

first_name=" John"
last_name=" Doe"
print(first_name.strip())
print(last_name.strip())

full_name=first_name+last_name
print(full_name)
print(full_name.strip())

sentence_three= "The lazy dog; ran so fast; it hit the wall."
results=sentence_three.split(";")
print(results)
print(len(results))

#Having the string r = '["E","W","C"]' #Manipulate it to display EWC
r = '["E","W","C"]'
r= r.replace('[','')
print(r)
r= r.replace(']','')
print(r)
r= r.replace('""','')
print(r)
r= r.replace(',','')
r="E","W","C"
r = "".join(r)
print(r)
#Split the below sentence using a semicolon i.e ; And display length of the result. “The lazy dog; ran so fast; it hit the wall.”
#first_name="  Joh.n"  last_name="   Do,e" Clean up and display Full name i.e John Doe 
#Having the string r = '["E","W","C"]' #Manipulate it to display EWC

#convert to 1.234
x=1234.4567
#cnvert to string
x=str(x)
print(x)


