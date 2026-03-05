                    #ARTHMETIC OPERATIONS
a = 10;
b = 3;

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)

print(a % b)
print(a ** b)


                
x = input("Enter first no.: ")
y = input("Enter second no.: ")

print(x)
print(y)
print(x, y)
print(x + y)
print(type(x), type(y))

x = int(input("Enter first no.: "));
y = int(input("Enter second no.: "));



                   #RELATIONAL OPERATORS

a = input("enter first number: ")
b = input("enter sec. number: ")

print(a > b)
print(a == b)
print(a >= b)




                    #LOGICAL OPERATORS

a = int(input('enter a number: '))
print(a > 0 and a < 10) 

age = int(input('enter your age: '));
voterID = True
print(age > 18 and voterID)



                 #IDENTITY OPERATOR

a = [1, 2, 3];
b = a;
c = [1, 2, 3];

print(a is b)    #True
print(a is c)    #False
print(a is not c)  #True


                  #MEMBERSHIP OPERATOR

a = [1, 2, 3 ]
print(2 in a)   #True
print(4 in a)   #False
print(2 not in a) #False


                  #CONDITIONAL STATEMENTS

# IF
age = int(input('Enter your age: '));
print(age)
if age > 12:
    print('Eligible for vote')
print('Hello')

num = int(input('Enter a number: '))
if num > 0:
    print('Number is positive')

num1 = int(input('Enter first number: '))
num2 = int(input('Enter sec number: '))
if num1 > num2:
    print('first no. is greater')

#  IF - ELSE
num = int(input('Enter a number: '));
if num % 2 == 0:
    print('Enev number')
else:
    print('Odd number')

num = int(input('Enter a number: '))
if num > 0:
    print(f'{num} number is positive')
else:
    print(f'{num} number is negative')








