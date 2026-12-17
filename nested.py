age = int(input('Enter your age: '))

if age>18:
    register=input('Are you a registered voter yes or no:')
    if register=='yes':
        print('eligible to vote')
    else:
        print('You are not eligible to vote coz you are not a registered voter')
else:        
    print('you are not eligible to vote coz you are under age')

    
income=int(input('annual income'))
credit_score=int(input('Enter your credit score'))

if credit_score>700:
        if income>50000:
           print('loan approved')
        else:
            print('income requirement not met')
else:
        print('credit score to low')
    