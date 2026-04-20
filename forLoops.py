# for loop is used for iterating over a sequence 
# (that is either a list, a tuple, a dictionary, a set, or a string).



for x in 'Madiha':
    print(x)

for x in ['madiha','hadia','delulu']:
    print (x)

for x in [1,2,3]:
    print(x)    

colors=['red','black','blue']
for x in colors:
    print(x)    


colors=['red','black','blue']
for x in colors:
    print(x)    
    if x=='black':               #prints only red and black basically breaks at black.first iy goes over and print red 
       break                         #and then checks red!=black so no break but next time when it prints lack and then checks
                                   #black=black so break applied

colors=['red','black','blue']
for x in colors:
    if x=='black':   #prints only red bcuz here frst checks nd then prints when blac=black it breaks no printing of 
        break        #black as print is after break
    print(x)        

#CONTINUE STATEMENT=Do not print for the condition specified and continues for next
#BREAK STATEMENT=for the given condition donot print and get out of loop ,no next printing

for x in colors:
    if x=='black':         
        continue
    print(x)    




#The range() function returns a sequence of numbers, starting from 0 by default, 
# and increments by 1 (by default), and ends at a specified number    

for x in range(9):
    print (x)          #0-8

for x in range(3,8):  #specified starting point as 3 ends at 7
    print(x)

for x in range(3,31,3):   #specifeid the increment which is by default 1 but we set it to 3
    print(x)

#ELSE BLOCK IN FOR LOOP:
#The else keyword in a for loop specifies a block of code to be executed when the loop is finished:

for x in range(5):
    print(x)           #Print all numbers from 0 to 4, and print a message when the loop has ended
else:
    print("Finally finished")

for x in range(5):
    if x==3:
        break
    print(x)     #only 0,1,2 printed no else block printed
else:
    print('ala')    

    
#exercise use for loop to print sum of items in shopping cart

prices=[10,20,30]    
for x in prices:       #ok sum calculated but its printed 3 times as loop iterates 3 times
    print(sum(prices))

prices=[10,20,30]
total=0
for price in prices:
    total=total+price       #Here,print is under for loop soit will print on loop like first 10,then 30 and then 60
    print(f"Total: {total}")
    
prices=[10,20,30]
total=0
for price in prices:
    total=total+price     #here  print is not uder infuence of for loop so loop goes on calculating and final result stored 
print(f"Total: {total}")   #in total a& then separate rzlt printed once and is 60