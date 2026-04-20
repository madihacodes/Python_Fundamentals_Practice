#Lists are used to store multiple items in a single variable.

#Lists are one of 4 built-in data types in Python used to store collections of data,
#  the other 3 are Tuple, Set, and Dictionary, all with different qualities and usage.
#List items are ordered, changeable, and allow duplicate values.
#List items are indexed,

"""
Python Collections (Arrays)
There are four collection data types in the Python programming language:

List is a collection which is ordered and changeable. Allows duplicate members.
Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
Set is a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
Dictionary is a collection which is ordered** and changeable. No duplicate members.
"""


names=['ali','madiha','leo']
print(names)

names=['ali','madiha','leo']
print(names[0]) #prints only ali  doesnot modify lists but creates newone

names=['ali','madiha','leo']
print(names[1:2])

names=['ali','madiha','leo']
names[0]='alia'
print(names[:])

names=['ali','madiha','leo','ali']
print(names[:])
print(len(names))

list=['madiha',20,True]
print(list)

names=['ali','madiha','leo']
print(type(names))
if 'madiha' in names:   #to search something in list
    print('Yes,madiha found')

names=['ali','madiha','leo']
names[0:]=['alia','madi','lionel']
print(names)


thislist = ["apple", "banana", "cherry"]
thislist[1:2] = ["blackcurrant", "watermelon"]  #assigns two values in place of banana
print(thislist)

thislist = ["apple", "banana", "cherry"]  #replaces two values with one
thislist[1:3] = ["watermelon"]
print(thislist)


#insert item:The insert() method inserts an item at the specified index

names=['ali','madiha','leo']
names.insert(2,'hadia')
print(names)


#Append Items
#To add an item to the end of the list, use the append() method

names=['ali','madiha','leo']
names.append('hadia')
print(names)

#extend():to add one list items to other

names=['ali','madiha','leo']
no=[0,1,2]
names.extend(no)  
print(names)

#The remove() method removes the specified item.

names=['ali','madiha','leo'] 
names.remove('ali')      #if same thing more than 1 time,remove only removes the first occurence
print(names)


#The pop() method removes the specified index.If index not specified,removes last item
names=['ali','madiha','leo'] 
names.pop(1)
print(names)

#del keyword=can del specified index and whle list
no=[1,2,3,4,5]
del no[2]
print(no)
del no   #dels whole list


#The clear() method empties the list.
#The list still remains, but it has no content.
no=[1,2,3,4,5]
no.clear()
print(no)

thislist = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist):
  print(thislist[i])
  i = i + 1



#largest no in list

no=[1,20,30,50,100]
max=no[0]
for num in no:
    if num>max:
        max=num
print(max)