  #!davaleba 1

# weight = float(input("Your Weight (kg):"))
# height = float(input("youe Height (m):"))

# bmi = weight / (height ** 2)
# print("Body Mass Index = ", bmi)

# if bmi < 19:
#     print("You Are Under weight")

# elif bmi > 25:
#     print("You Are Over weight")

# else: 
#     print("You Are Normal weight")

# print("end")


 #!davaleba 2

# number1 = float(input("Num1 = "))
# number2 = float(input("Num2 = "))
# result = 0
# operator = input("arithmetic_operator is: ")

# if operator == "+":
#    result = number1 + number2

# elif operator == "-":
#    result = number1 - number2

# elif operator == "*":
#     result = number1 * number2

# elif operator == "/":
    
#     if number2 == 0:
#       result = "Cannot divide by zero"
     
#     else:  
#        result = number1 / number2
# else:
#     result = "invalid operator" 

# print(number1, operator, number2, "=", result)

# print("end")


#!davaleba 3

print("შიყვანეთ 3 რიცხვი")
number1 = float(input("Num1 = "))
number2 = float(input("Num2 = "))
number3 = float(input("Num3 = "))

if number1 == number2 or number2 == number3 or number1 == number3:
    print("შიყვანეთ განსხვავებული რიცხვები")
    number1 = float(input("Num1 = "))
    number2 = float(input("Num2 = "))
    number3 = float(input("Num3 = "))
if  number1 == number2 or number2 == number3 or number1 == number3:
    print("მცდელობები ამოიწურა")
else:
    largest = number1 
    if number2 > largest:
        largest = number2
    if number3 > largest:
        largest = number3
    print("Max Number is = ", largest)

print("end")















# a = 10
# a += 5
# a += 5

# a -= 5
# a = a - 5

# a = a ** 5
# a **=5

# print(a)

# print(True and False)
# print(True and True)
# print(False and True)
# print(False and False)

# print(not True and False)
# print(not True and True)
# print(not False and True)
# print(not False and False)

# print(not (True and False))
# print(not (True and True))
# print(not (False and True))
# print(not (False and False))

# print(4 and 5)
# print(-8 and 5)

# print(None and 0.0)

# print(4 or 5)
# print(-8 or 5)

# print(None or 0.0)

# print(True and True and False and True)
# print(True or True or False or True)

# print(" " and 5 and -3.14 and "hello" and True and 0.0 and None)
# print(" " or 5 or -3.14 or "hello" or True or 0.0 or None)

# a = 8
# b = 5

# print(a == b)
# print(a != b)
# print(a > b)
# print(a < b)
# print(a >= b)
# print(a <= b)

# print(10 < 15)

# print(10 < 15 and 15 > 10)
# print(10 <15 > 11)

# print(10 < 12 > 14)

# name  = "levan "
# name = "Levan" 
# print("levan" ==  "Levan")

# print("b" < "c")

# print("A" > "a")

# a = 500
# b = 500

# print(a is b)
# print(id(a))
# print(id(b))


# a = [500]
# b = [500]

# print(a == b)
# print(a is b)

# print(id(a))
# print(id(b))

# a = int("500")
# b = int("500")

# print(a == b)
# print(a is b)

# print(id(a))
# print(id(b))


# if True: print("hello word")

# if True:
#     print("this block will be executed")
#     print("hello word")
#     print("end  of block")

# a = 5
# b = 10
# if a < b:
#     print("a is less then b")


# a = 5
# b = 10
# if a > b:
#     print("a is less then b")
# else:
#     print("this is else block")


# a = 5
# b = 10

# if a == b:
#     print("a is equal to b")
# elif a > b:
#     print("a is greater then b")
# elif a < b:
#     print("a is less then b")
# else:
#     print("a is less then b")


# name = input ("name1")
# name = input ("name2")

# if name1 == "otar":
#     print("hello Otar")
# elif name2 == "luka":    

# username = "admin"
# userpassword = "123456"


# user_name = input("enter your username: ")
# user_password = input("enter your password")


# try:
#     num1 =int(input("enter first number: "))
#     num2 = int(int("enter second number: "))

#     print(num1 / num2)
# except ValueError:
#     print("plese  enter divide number10")


  