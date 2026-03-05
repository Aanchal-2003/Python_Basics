               # STRING

name = 'Admin'
print(name[0])

    # Looping

name = 'Admin'
for i in name:
    print(i)

name = 'Admin'
print(len(name))

print(name[:3])

print(name[2:])

print(name.lower())
print(name.upper())

name = '      Admin Panel'
print(name.strip())


name = 'Admin!!!'

print(name.rstrip('!'))
print(name.replace('A', 'B'))

str1 = "hello"
catStr1 = str1.capitalize()
print(catStr1)

str2 = "hello WorlD"
capStr2 = str2.capitalize()
print(capStr2)

name = "Adminanan"
countName = name.count("a")
print(countName)

name = "Admin Adminnn"
print(name.center(1))
print(name.endswith("n"))
print(name.find('m'))
print(name.index('n'))
print(name.isalnum())
print(name.isalpha())
print(name.islower())
print(name.isprintable())
print(name.isspace())
print(name.isalpha())
print(name.isupper())
print(name.startswith('A'))
print(name.swapcase())
print(name.title())

                    # LIST

mylist = ["vimal", 1111, "city", True, 10.5, 2222, 4444, 5555, 8, 5, 9.67]
print(mylist)
print(type(list))
print(mylist[2])
print(mylist[-2])

if 'tom' in mylist:
    print('Present')
else: 
    print('Absent')

print(mylist[-5: -2])
print(mylist[-5:])
print(mylist[4:])
print(mylist[:4])
print(mylist[:-4])
print(mylist[:-4])
print(mylist[::2])
print(mylist[-6:-1:2])
print(mylist[1:8:2])

mylist.append('Apple')
print(mylist)

newlist = [1, 5, 2, 5, 7, 3, 5, 9, 2]
newlist.sort(reverse=True)
print(newlist)

newlist.reverse()
print(newlist)
print(newlist.index(5))





















