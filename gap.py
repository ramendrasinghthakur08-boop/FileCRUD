# i = int(input("tell me number : "))
# if i % 2==0:
#     print("it is a even number ")
# else:
#     print("it is a odd number")

# print("Welcome to the Rollercoster! ")
# height = int(input("please enter your height :  "))
# bill =0
# if height >= 120:
#     print("you can ride the rollercoster ")
#     age = int(input("tell me your age"))
#     if age <= 12:
#         bill =5
#         print("your roller coster bill is 5$.")
#     elif age <=18:
#         bill = 7
#         print("your roller coster bill is 7$.")
#     elif age<=21:
#         bill = 12
#         print("your roller coster bill is 12$.")
#     photo = input("do you want a photo of your ride?  ")
#     if photo =="y":
#         bill += 3
#     print(f"your final bill is ${bill}")


# else:
#     print("Sorry you are not eligibile to ride roller coster try next time.")

print("welcome to python pizza deliveries!")
amount = 0
size = input("what size pizza do you want?  S, M or L : ")
if size == "s":
    amount = 15
    pepperoni_s = input ("Do you want pepporoni on your pizza? Y or N : ")
    if pepperoni_s == "y":
        amount += 2

elif size == "m":
    amount = 20
    pepperoni_m = input ("Do you want pepporoni on your pizza? Y or N : ")
    if pepperoni_m == "y":
        amount += 3
elif size == "l":
    amount = 25
    pepperoni_l= input ("Do you want pepporoni on your pizza? Y or N : ")
    if pepperoni_l == "y":
        amount += 3

extra_cheese = input ("Do you want extra cheese on your pizza? Y or N : ")
if extra_cheese == "y":
    amount += 1
print(f"your final bill is ${amount}")
