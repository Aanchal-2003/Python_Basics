# IF-ELIF-ELSE

marks = 86;
if marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
elif marks >= 60:
    print("C")
else:
    print("FAIL")


num = int(input("enter a number: "));
if num > 0:
    print("positive")
elif num < 0:
    print("negative")
elif num == 0:
    print("zero")
else:
    print("Invalid number")


day = input("Enter a day: ");
if day == "mon":
    print("Weekday")
elif day == "tue":
    print("Weekday")
elif day == "wed":
    print("Weekday")
elif day == "thu":
    print("Weekday")
elif day == "sat":
    print("Weekend")
elif day == "sun":
    print("Weekend")
else:
    print("Invalid")


                   # NESTED IF

num = int(input("Enter a number: "));
if num > 0:
    if num % 2 ==0:
        print("EVEN")
    else:
        print("ODD")


                  # MATCH CASE

day = int(input("Enter day: "));
match day:
    case 1:
        print("Mon")
    case 2:
        print("Tue")
    case 3:
        print("Wed")
    case _:
        print("Inavlid day")


a = 10;
b = 5;
opr = input("Enter opr: ");
match opr:
    case '+':
        print(f'{a + b}')
    case '-':
        print(f'{a - b}')
    case '*':
        print(f'{a * b}')
    case '/':
        print(f'{a / b}')
    case '//':
        print(f'{a // b}')


                    # LOOPS

 # FOR LOOP
for i in range(5):
    print(i)

for i in range(1, 20):
    print(i)

for i in range(10, 100, 5):
    print(i)

num = int(input("enter a Number: "));

for i in range(1, 11):
    print(f'{num}*{i} = {num*i}' )

for i in range(1, 10):
    if i % 2 == 0:
        print(i)

# Iterating over string
name = 'Abhishek';
for i in name:
    print(i, end=",")

name = 'Abhishek';
for i in name:
    print(i.upper(), end=",")

# Iterating over list
mylist = ["apple", "banana", "papaya"];

for i in mylist:
    print(i.capitalize())


 # WHILE LOOP
count = 1;

while(count <= 5):
    print(count)
    count += 1
print("Loop finished")


count = 5;
while count > 0:
    print(count)
    count -= 1

num = int(input("Enter  a number: "));
i = 1;
while i <= 10:
    print(num*i)
    i += 1

               # BREAK STATEMENT
for i in range(1, 10):
    print(i)
    if i == 5:
        break

               # CONTINUE STATEMENT
for i in range(10):
    if i == 5:
        continue
    print(i)

                # PASS STATEMENT
for i in range(10):
    if i == 5:
        pass
    print(i)





