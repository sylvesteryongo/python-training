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
#Write a program that displays a numbers 1 to 50 inside a list.
#2. From 1 above display the ones divisible by 7 or 5 inside a list.
#3. Find sum and average of values in the range between 10 to 40.
#4. Put in a list the first 10 odd numbers between 10 to 50. 
#5. write a program that takes a number as input and prints its multiplication table up to 10 using a for loop.
#6. write a program that counts and prints the number of even numbers between 1 and 50 using a for loop
#7. ls1 = [ (“Jay”, ‘20’), (“Mo”, ‘30’), (“Mya”, ‘32’) ]Display the total quantity of the 3 above

