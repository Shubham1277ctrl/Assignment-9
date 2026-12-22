# Write a program which accepts one number and checks whether it is divisible by 3 and 5.
# --> 

Num = int(input("Enter A Num Of Your Choice :"))

if Num % 3 == 0 and Num % 5 == 0:
    print(Num,"IS divisible by 3 and 5")
else:
    print(Num,"Is not divisible by 3 and 5")