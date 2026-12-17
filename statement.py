#if statement
if 20>50:
      print('20 is greater')
else:
      print('20 is less than')



      password='Admin1234'
      correct_password='Admin1234'

      if correct_password==password:
            print('Access granted')
      else:
            print('Access denied')

#if a variable temparatureis above 30 print too hot otherwise print normal tmperature
#if elif else
# age above 60 old if
# age above 25 adult elif
# age above 14 Teenage elif
# otherwise a child  else
age=70
if age>60:
     print('old')
elif age>25:
      print('Adult')
elif age>14:
      print('Teenager')
else:
      print('child')
      #check is a variable temperature is above 40 print too hot,temperarture above 25 print 
      #normal temperature above 15 print warm temperature otherwise cold temperature.
Temperature=10
      
if Temperature>40:      
      print('Too hot')
elif Temperature>25:
      print('Normal Temperature')
elif Temperature>15:
      print('Warm Temperatuer')
else:
      print('Cold Temperature')
  # 1. Take three inputs from a user, separately. Print the largest of the numbers.
   # Hint: Determine what type of data is taken in as input.

#Write a Python program that checks if a variable x is between 10 and 20 (inclusive)
#and if another variable y is greater than 100. If both conditions are true, print "Conditions met", otherwise print 
#"Conditions not met"


#2.Take as input from a user the temperature if the temperature is above 30°C display “The temperature is too high”,if 
#the temperature is above 15 display “Normal temperature” otherwise display “Cold temperature”
Temperature=40

if Temperature>30:
      print('too high')
elif Temperature>15:
      print('Normal Temperature')
else:
      print('Cold Temperature')

#Write a Python program that checks if a variable x is between 10 and 20 (inclusive)
#and if another variable y is greater than 100. If both conditions are true, print "Conditions met", otherwise print 
#"Conditions not met"
#x = int(input(150))
#y = int(input(40))

#if 10 <= x <= 20 and y > 100:
      #print('condition met')
#else:   
     # print('Condition not met')  
 
#Write a Python program that checks if a variable password is equal to the string "secret123". If it is, print "Access   
#granted", otherwise print "Access denied"

password="secret123"
correct_password="secret123"

if correct_password==password:
    print("access granted")
else:
      print("access denied")
#1.Assume start_date = '2024-01-01' and end_date = '2024-12-31'. Write 
#a conditional statement that checks:
#• If start_date comes before end_date, print "Valid period"
 # If start_date is after end_date, print "Invalid period".
# If both dates are the same, print "One-day period".
start_date = '2024-01-01'
end_date= '2024-01-01'

if start_date<end_date:
      print("valid date")
elif start_date>end_date:      
      print("invalid date")
else:  
      print("one day period")
#2.Given two strings str1 and str2, write a conditional statement that 
#checks:
#• If str1 is longer than str2, print "str1 is longer".
#• If str2 is longer than str1, print "str2 is longer".
#• If both have equal length, print "Both are of equal length"
   
name1 =input('Kyle is laughing:')
name2 =input('Kyle is crying:')
if len('name1')>len('name2'):
       print('name1 is longer')
elif len('name2')>len('name1'):
      print('name2 is longer')
else:
      print('Both are of equal length') 
# 3.Given a list valid_ids = [101, 102, 103] and a variable user_id = 105, write a 
#conditional statement that:
#• Prints "Access Granted" if user_id is in valid_ids.
#• Prints "Access Denied" if user_id is not in valid_ids.
#4.Given a variable value that could be of any type, write a conditional statement that:
#• Prints "String Detected" if value is a string.
#• Prints "Integer Detected" if value is an integer.
#• Prints "Unknown Type" for any other type.


