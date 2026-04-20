name='ali'
age=20
new_patient=True

nam=input('what si ur nae?')
clr=input('fvrt clr?')
print(nam ,'lkes',clr)  

birth=(input('tell by: '))
age=2026- int(birth)
print(age)


len('Madiha')

print('my age is',29,'years old')
print('my age is '+str(29)+' years old')


bacon=320
print(bacon)
bacon=bacon+1
print(bacon)


print('spam'+'spamspam')
print('spam '*3)


print('hello'=='hello')


course='deep learning'
print(course[0:]) #deep learning
print(course[0:5]) #deep
print(course[:5])#deep
print(course[1:]) #eep learning
print(course[1:-1])#eep learnin

#formatted strings=use as for placeholder functions

first='madiha'
last='arif'
msg1=f'{first} {[last]} is a student'#madiha ['arif'] is a student
msg=f'{first} [{last}] is a student'#madiha [arif] is a student
print(msg)

#string methods
course='deep learing'
print(len(course)) #12 includes spacing
print(course.capitalize()) # Deep learing
print(course.lower())#deep learing
print(course.upper())#DEEP LEARING
print(course.find('g')) #index11
print(course.replace('deep','self')) #self learing
print('deep' in course ) #True
print(course.title()) #Deep Learing



#augmented operators
x=4
x+=3
print(x)#7

#precedence
x=10+4*2**2 #26
print(x) #first parentheses  then exponent=** then div or multiplication then add or subtract

x=(10-3)+4*3**2
print(x) # 43

y=20/10+(3+4-4/8*5)**2*3#62.75
print(3+4-4/8*5)
print(y)

#if statemenst


is_hot=False
is_cold=True
if is_hot:
    print('Its a hot day')
    print('drink plenty of water')
elif is_cold:
    print('its a cold day')
    print('wear warm clothes')
else :
    print('its a lovely day')        #whne both will be false it will be executed
print('Enjoy your day')    #will be excuted everytime


#logical operators

has_high_income=True
has_good_credit=False

if has_high_income and has_good_credit:
    print('Eligible for loan') #when both are trrue
else:
    print('Not eligible')    #when either is false

has_high_income=False
has_good_credit=False

if has_high_income or has_good_credit:
    print('Eligible for loan') #when either is true
else:
    print('Not eligible')    #when both false

has_good_credit=True
has_criminal_record=False

if has_good_credit and not has_criminal_record:
    print('Eligible for loan')


#Comparison operators

temp=15

if temp>30:
    print('Its a hot day')
elif temp<10:
    print('Its a cold day')
else:
    print('its neither hot or cold')        


name='Madiha'

if len(name)<3:
    print('name must be 3 character long')
elif len(name)>50:
    print('name must be a max of 50 charcters')
else:
    print('name looks good')    
        
