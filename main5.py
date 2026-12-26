#! davaleba 1

# print("გამოთვალეთ შეყვანილი რიცხვის ფაქტორიალი")

# fac = int(input("შეიყვანეთ რიცხვი: "))
# N = 1

# for i in range(fac, 0, -1):
#     N = N * i

# print(f"{fac}-ის ფაქტორიალი არის {N}")

#! davaleba 2

# print("გამრავლების ტაბულა 1-დან 9-ის ჩათვლით")

# for i in range(1, 10):
#     for j in range(1, 10):
#         print(f"{i} * {j} = {i * j}")


#! davaleba 3

print("გადახდის აპარატით თანხის შეტანა")

amount = 50

print("გადასახდელი თანხა არის:", amount, "ლარი")

while amount > 0:
    bill = int(input("შეიტანეთ კუპიურა: "))

    if bill == 5 or bill == 10 or bill == 20:
        amount = amount - bill

        if amount > 0:
            print("დარჩენილია:", amount, "ლარი")
    else:
        print("შეიტანეთ ვალიდური კუპიურა")

print("გადახდა დასრულებულია")
print(f"თქვენი ხურდაა {abs(amount)} ლარი")









# 
# print("hello word")
# while True:
#     # print("this is loop")
#     # print("this is a second line inthe loop")

#     print("end")
# print("start")
# num1 = 1
# num2 = 10

# while num1 < num2:
#     print(num1)

#     num1=10
#     print (num1)
#     num1 +=1
#     print(num1)

#     print("end")

# print("start")
# counter = 1
# while counter <=5:
#     print("hello word")
#     counter += 1
# else:

#     print("end")


# while True:
#     print ("hello word")
#     break
#     print("end of while")
#     print("end")


# password = "admin"
# while True:
#     user_password = input("enter password")

#     if user_password == password:
#         print("login Successful")
#         break
# else:
#     print("password incirect")


# password = "admin"

# attempts = 3

# while attempts > 0:
#     user_password = input("Enter password: ")

#     if user_password == password:
#         print("Login Successful")
#         break

#     attempts -= 1
#     print(f"Login Failed, password is incorrect. You have {attempts} attempts left.")
# else:
#     print("Login Failed, you have no attempts left.")



# password = "admin"
# attempts = 3

# while attempts > 0:
#     user_password = input("Enter password: ")

#     if user_password == password:
#         print("Login Successful")
#         break

#     elif user_password == "":
#         print(f"Empty password is not allowed. you have {attempts} attempts left.")
#         continue

#     attempts -= 1
#     print(f"Login Failed, password is incorrect. You have {attempts} attempts left.")
# else:
#     print("Login Failed, you have no attempts left.")
    


# text = "hello world!"

# for char in text:
#     print(char)

# name = "levan"
# for i in name:
#     print (name)


# for i in range(10):
#     print(i)

# for i in range(10):
#     print(i)

# for i in range(5):
#     print("Hello World!")


# for i in range(1, 11):

#     print(i)

# for i in range(1, 11):

#     print(f"iteration {i}, i={i}")


# for i in range(1, 11, 2):
#     print(i)


# name = "levan"
# iterator = iter(name)
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))


# for i in range(1, 6):
#     for j in range(1, 6):
#         print(f"i={i}, j={j}")

#import random
#print(random.randint(1,10))
#print(random.randrange(1,10))
#print(random.random())


# import random
# number = random.randint(1,100)
# attempts = 5

# print("guess number is: ",20 )
# while attempts > 0:
#     guess = input("Enter number 1-100: ")

#     if guess == number:
#         print("you are win")
#         break

#     elif guess == "":
#         print(f"Empty number is not allowed. you have {attempts} attempts left.")
#         continue

#     attempts -= 1

#     print(f" number is incorrect. You have {attempts} attempts left.")
# else:
#     print("Login Failed, you have no attempts left.")



# number = input("შეიყვანეთ ჩაფიქრებული რიცხვი: ")
# attempts = 5

# while attempts > 0:
#     guess = input("შეიყვანეთ გამოსაცნობი რიცხვი: ")

#     if guess == number:
#         print("გილოცავ! შენ გამოიცანი რიცხვი!")
#         break
#     elif guess > number:
#         print("შენ მიერ შეყვანილი რიცხვი მეტია.")
#     else:
#         print("შენ მიერ შეყვანილი რიცხვი ნაკლებია.")

#     attempts -= 1
#     print(f"დაგრჩა {attempts} სიცოცხლე.")
# else:
#     print(f"შენ წააგე! ჩაფიქრებული რიცხვი იყო {number}.")