fruits=['mango','oranges','limon','apples']
for i in fruits:
    print(i)
    #display techcamp 10 times

numbers=[1,2,3,4,5,6,7,8,9,10]
for num in numbers:
    print('techcamp')

#alex 100 times
#range(start,end+1) used to create a sequence of numbers
numbers=list(range(1,100))
print(numbers)

for i in numbers:
    print ('alex')

    #display even numbers btwn 1 to 50 using loop

my_list=(range(1,51))
div=[]
for i in my_list:
    if i%2==0:
        div.append(i)

        print(div)

         

#display number divisible by 5 bwtn 100 and 200 using loop

numbers=(range(100,201))
div=[]
for i in numbers:
    if i%5==0:
        div.append(i)
    print(div)
#display numbers divisible by 5 and 7 between 1 and 200 using loop
num=(range(1,201))
div=[]
for i in num:
     if i % 5 == 0 and i % 7 == 0: 
      div.append(i)
print(div)

#3 attempts   
lst=list(range(1,4))
attempts=3

for i in lst:
    pin=input('Enter your pin')
    correct_pin='2580'
    if pin==correct_pin:
        print('access granted')
        break
    else:
        rem_attempts=attempts-i
        if rem_attempts>0:
         print(f'wrong pin try again you have {rem_attempts} attempts remaining')
        else:
            print('Account blocked')

            
    
      