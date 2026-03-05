                             # TUPLE

tuple1 = (1, 'city', True, 4.5, 'rahul', 2222, False)
print(tuple1)
print(type(tuple1))

# Indexing
print(tuple1[1])
print(tuple1[-1])

# 'in' keyword
if 'rahul' in tuple1:
    print('Present')
else:
    print('Absent')

# Range of index
print(tuple1[1:8:2])
print(tuple1[-6:-1])
print(tuple1[4:])
print(tuple1[-4:])
print(tuple1[:6])
print(tuple1[:-2])
print(tuple1[::2])
print(tuple1[0:7:3])

# Manupulating Tuple: Convert into list and then update and again into tuple -> Tuple is updated
mylist = list(tuple1)
print(mylist)
mylist.append("Russia") #add item
mylist.pop(3)           #remove item
mylist[2]="Goa"         #change item
print(mylist)
tuple1 = tuple(mylist)
print(tuple1)

# Concatinating two tuples
tuple2 = (1, 22, 333, 4444)
tuple3 = tuple1 + tuple2
print(tuple3)

#Tuple Methods
res = tuple3.count(1)
print(res)

res1 = tuple3.index(22)
print(res1)

res3 = tuple3.count(1)
print(res3)

                                  # DICTIONRY

info = {'name': 'anu', 'age': 14, 'eligible': True}
print(info)
print(type(info))
print(info['name'])
print(info.get('eligible'))
print(info.values())      #get all values
print(info.keys())        #get all keys
print(info.items())       #get all key-value pairs

info.update({'age':23})   #update key-value
print(info)
info.update({'DOB':2003}) # create key-value
print(info)

info.clear()              #remove all items from dictionary
print(info)

info = {'name': 'anu', 'age': 14, 'eligible': True, 'city': 'jaipur'}

info.pop('eligible')   
print(info)
info.popitem()        # remove last item
print(info)

del info['name']
print(info)

info2 = {'name': 'anu', 'age': 14, 'city': 'jaipur'}
print(info2.get('age'))
print(info2['age'])

print(info2['name'])

info2.update({'DOB':2020})
print(info2)

del info2['DOB']
print(info2)
print(info2.keys())

 
                                    # FUNCTIONS

def demo(name):
    print('Hello', name)
demo('Minu')

# Default arguments
def demo(name, fname='John', mname='Tom'):
    print('Hello', name, fname, mname)
demo('Minu')

#Keyword arguments
def demo(name, fname, mname):
    print('Hello', name, fname, mname)
demo(mname='Tom', fname='John', name='Minu')

# Required arguments
def demo(name, fname, mname):
    print('Hello', name, fname, mname)
demo('Minu', 'Sinu')  # gives error as 3 arguments are required

# Variable length arguments
def demo1(*name):
    print('Hello', name)
    print('Hello', name[0])
    print('Hello', name[0], name[1])
demo1('Minu', 'Sinu') 


# 'return' keyword
def demo(name, fname, mname):
    return "Hello", name + "" + fname + "" + mname

print('Tom', 'John', 'Minu')









