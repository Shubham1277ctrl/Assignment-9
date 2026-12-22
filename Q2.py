# Q1. Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.
#-->

def Display(No1,No2):

    if (No1 > No2):
        print(No1, "is grater then No2")
    elif(No2 > No1):
        print(No2,"is grater then No1")
    else:
        print("Both num are qeual")

Display(5,5)
