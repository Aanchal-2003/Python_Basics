num = [1, 2, 3, 4]
num2 = num.copy()
print(num2)

num = [1, 2, 3]
num2 = [4, 5, 6]
print(num + num2)

num.insert(1, 5)
print(num)


                      # SET

info = {1, "city", 19.5, 2, 19.5, False, True}
info = {1, 2.4, 'city', True}
print(info)

for i in info:
    print(i)

a = {1, 2, 3, 6, 4}
b = {3, 4, 1, }
c = a.union(b)
print(c)

a.update(b)
print(a)

d = a.intersection(b)
print(d)

a.intersection_update(b)
print(a)

e = a.symmetric_difference(b)
print(e)

a.symmetric_difference_update(b)
print(a)

g = a.difference(b)
print(g)

a.difference_update(b)
print(a)

c = a.isdisjoint(b)
print(c)

d = a.issuperset(b)
print(d)

e = a.issubset(b)
print(e)

a = {1, 2, 3, 6, 4}

a.add(9)
print(a)

a.update('7')
print(a)

a.remove(4)
print(a)

a.discard(3)
print(a)

a.pop()
print(a)

a.del()
print(a)

a.clear()
print(a)