#A nested loop is a loop inside a loop.
#The "inner loop" will be executed one time for each iteration of the "outer loop":

for x in range(4):
    for y in range(2):
        print(f"[{x},{y}]")

#Tough exercise
num=[5,2,5,2,2]

for x_count in num:
    output=''
    for count in range(x_count):
        output=output+'x'
    print(output)
  


num=[2,2,2,2,8]
for x_count in num:
    output=''
    for count in range(x_count):
        output=output+'x'
    print(output)    

     
adj=['red','big','tasty'] 
fruits=['apple','banana','cherry']

for x in adj:
    for y in fruits:
     print(x,y)

#The pass Statement:for loops cannot be empty, but if you for some reason have a for loop with no content, 
# put in the pass statement to avoid getting an error.

for x in[1,2,3]:
   pass